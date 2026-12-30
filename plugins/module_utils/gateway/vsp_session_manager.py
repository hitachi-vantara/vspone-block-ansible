from __future__ import absolute_import, division, print_function
__metaclass__ = type

import json
import ssl
import threading
import time
import atexit
import urllib.error as urllib_error
from ansible.module_utils.urls import socket
from ansible.module_utils.urls import open_url

try:
    from .retry_utils import get_retry_delay, http_error_message
    from ..common.ansible_common import mask_token
    from ..common.hv_api_constants import API
    from ..common.hv_log import Log
    from ..common.vsp_constants import Endpoints
    from ..message.vsp_session_msgs import VSPSessionValidationMsg
    from ..common.vsp_errors import (
        VspSessionTokenGenerationError,
        VspRestApiError,
    )
except ImportError:
    from .retry_utils import get_retry_delay, http_error_message
    from common.ansible_common import mask_token
    from common.hv_api_constants import API
    from common.hv_log import Log
    from common.vsp_constants import Endpoints
    from message.vsp_session_msgs import VSPSessionValidationMsg
    from common.vsp_errors import (
        VspSessionTokenGenerationError,
        VspRestApiError,
    )

logger = Log()

GET_SESSIONS = "v1/objects/sessions"
CREATE_SESSION = "v1/objects/sessions"
DELETE_SESSION = "v1/objects/sessions/{}"
GET_SESSION_BY_ID = "v1/objects/sessions/{}"


def mask_dict_tokens(data: dict) -> dict:
    """
    Mask all token values in a dictionary using mask_token (default n=12).

    Args:
        data (dict): Dictionary with values as tokens (UUID-like strings).

    Returns:
        dict: New dictionary with masked token values.
    """
    return {k: mask_token(v) for k, v in data.items()}


def mask_key_in_dict(data, visible_length=12, mask_char="X", key="token"):
    """
    Masks the value of `key` in the given dict so only the last `visible_length`
    characters are visible. Mutates the dict in place.

    - If the key is missing, None, or not a string, the dict is left unchanged.
    """
    if not isinstance(data, dict):
        return data

    result = data.copy()
    token = data.get(key)

    if not isinstance(token, str):
        return data

    if len(token) > visible_length:
        result[key] = (
            mask_char * (len(token) - visible_length) + token[-visible_length:]
        )

    return result


class SessionManager:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        with self._lock:
            self._initialize()

    def _initialize(self):
        if self._initialized:
            return
        self._state_lock = threading.RLock()
        self._connection_locks = {}
        self.token_to_session_id_map = {}
        self.token_to_connection_info_map = {}
        self.current_sessions = {}

        # Thread management
        self.active_threads = []
        self.stop_event = threading.Event()

        # only register once
        if not hasattr(self, "_cleanup_registered"):
            atexit.register(self.cleanup)
            self._cleanup_registered = True
        self._initialized = True

    def cleanup(self):
        success = self.discard_sessions()
        if success:
            logger.writeDebug("SessionManager - cleanup completed.")
        else:
            logger.writeError("SessionManager - cleanup incomplete; sessions retained for retry.")
        return success

    @staticmethod
    def _connection_key(connection_info):
        return (
            connection_info.address,
            connection_info.username,
            getattr(connection_info, "validate_cert", False),
            getattr(connection_info, "ca_cert", None),
            getattr(connection_info, "client_cert", None),
            getattr(connection_info, "client_key", None),
        )

    def _connection_lock(self, connection_info):
        key = self._connection_key(connection_info)
        with self._state_lock:
            return self._connection_locks.setdefault(key, threading.RLock())

    def get_current_session(self, connection_info):
        key = self._connection_key(connection_info)
        with self._connection_lock(connection_info):
            with self._state_lock:
                value = self.current_sessions.get(key)
            if value is not None:
                return value
            token = self.generate_token(connection_info)
            with self._state_lock:
                self.current_sessions[key] = token
            return token

    def renew_session(self, connection_info, expired_token=None):
        key = self._connection_key(connection_info)
        with self._connection_lock(connection_info):
            with self._state_lock:
                current = self.current_sessions.get(key)
                if expired_token is not None and current is not None and current != expired_token:
                    return current
                self.current_sessions.pop(key, None)
            token = self.generate_token(connection_info)
            with self._state_lock:
                self.current_sessions[key] = token
            return token

    def get_sessions(self, connection_info):
        end_point = GET_SESSIONS
        response = self._make_request(
            connection_info=connection_info,
            method="GET",
            end_point=end_point,
            data=None,
        )
        return response

    def get_session_by_id(self, connection_info, id, token):
        try:
            end_point = GET_SESSION_BY_ID.format(id)
            response = self._make_request(
                connection_info=connection_info,
                method="GET",
                end_point=end_point,
                token=token,
                data=None,
            )
            logger.writeDebug(
                "GW:get_session_by_id:response={}", mask_key_in_dict(response)
            )
            return response
        except Exception as ex:
            logger.writeDebug("GW:get_session_by_id:=Exception{}", ex)
            raise ex

    def create_session(
        self, connection_info, alive_time=None, authentication_timeout=None
    ):
        if alive_time is None:
            alive_time = 300
        payload = {"aliveTime": alive_time}
        if authentication_timeout is not None:
            payload["authenticationTimeout"] = authentication_timeout
        end_point = CREATE_SESSION
        response = self._make_request(
            connection_info=connection_info,
            method="POST",
            end_point=end_point,
            data=payload,
        )
        return response

    def generate_token(self, connection_info):
        end_point = Endpoints.SESSIONS
        try:
            response = self._make_request(
                connection_info=connection_info,
                method="POST",
                end_point=end_point,
                data=None,
            )
        except Exception as e:
            logger.writeException(e)
            err_msg = VSPSessionValidationMsg.FAILED_TO_GENERATE_TOKEN.value.format(
                str(e)
            )
            raise VspSessionTokenGenerationError(err_msg)

        if not isinstance(response, dict):
            raise VspSessionTokenGenerationError("Session response must be a JSON object.")
        session_id = response.get(API.SESSION_ID)
        token = response.get(API.TOKEN)
        if session_id is None or not isinstance(token, str) or not token:
            raise VspSessionTokenGenerationError("Session response is missing its session ID or token.")
        logger.writeDebug(
            "generate_token session id = {} token = {}", session_id, mask_token(token)
        )
        with self._state_lock:
            self.token_to_session_id_map[token] = session_id
            self.token_to_connection_info_map[token] = connection_info
        return token

    def _make_request(
        self,
        connection_info,
        method,
        end_point,
        token=None,
        data=None,
        _retry_attempt=0,
        _deleting_session=False,
    ):

        url = f"https://{connection_info.address}/ConfigurationManager/" + end_point
        original_data = data

        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }
        username = None
        password = None
        if token:
            headers["Authorization"] = f"Session {token}"
        else:
            username = connection_info.username
            password = connection_info.password

        if data is not None:
            data = json.dumps(data)

        logger.writeDebug("url = {}", url)
        logger.writeDebug("method = {}", method)

        MAX_TIME_OUT = 300

        try:
            response = open_url(
                url=url,
                method=method,
                headers=headers,
                data=data,
                use_proxy=False,
                timeout=MAX_TIME_OUT,
                url_username=username,
                url_password=password,
                force_basic_auth=True if username else False,
                validate_certs=getattr(connection_info, "validate_cert", False),
                client_cert=getattr(connection_info, "client_cert", None),
                client_key=getattr(connection_info, "client_key", None),
                ca_path=getattr(connection_info, "ca_cert", None) if getattr(connection_info, "validate_cert", False) else None,
            )
        except socket.timeout as t_err:
            logger.writeError(f"SessionManager._make_request - TimeoutError {t_err}")
            raise TimeoutError(t_err)
        except urllib_error.HTTPError as err:
            logger.writeError(f"SessionManager._make_request - HTTPError {err}")

            if err.code == 503:
                if _retry_attempt < 5:
                    delay = get_retry_delay(err, _retry_attempt + 1)
                    err.close()
                    logger.writeDebug(
                        f"Server temporarily busy, retrying in {delay} seconds."
                    )
                    time.sleep(delay)
                    return self._make_request(
                        connection_info,
                        method,
                        end_point,
                        token=token,
                        data=original_data,
                        _retry_attempt=_retry_attempt + 1,
                        _deleting_session=_deleting_session,
                    )
            raise VspRestApiError(http_error_message(err)) from err
        except (ssl.SSLError, urllib_error.URLError) as err:
            err_str = str(err)
            logger.writeError(f"SessionManager._make_request - SSL error: {err}")
            _client_cert_kws = ("private key", "bad certificate", "sslv3 alert bad", "client auth")
            if any(kw in err_str.lower() for kw in _client_cert_kws):
                raise VspRestApiError(f"client certificate verify failed: {err_str}")
            raise VspRestApiError(f"certificate verify failed: {err_str}")
        except Exception as err:
            logger.writeException(err)
            raise err

        if _deleting_session and response.status not in (200, 204):
            raise VspRestApiError(
                f"Session deletion was not confirmed: HTTP {response.status}"
            )
        if response.status == 204:
            return b""
        if response.status not in (200, 201, 202):
            error_msg = http_error_message(response)
            logger.writeError("error_msg = {}", error_msg)
            raise VspRestApiError(error_msg, response.status)

        return self._load_response(response)

    def _load_response(self, response):
        """
        Returns a dict if JSON, raw bytes if binary, or string if plain text.
        """
        try:
            # Attempt to decode as UTF-8 text
            content = response.read()
            try:
                text = content.decode("utf-8")
            except UnicodeDecodeError:
                # Binary data fallback
                logger.writeDebug(f"Binary response received: {len(content)} bytes")
                return content

            # Attempt to parse as JSON
            try:
                return json.loads(text)
            except json.JSONDecodeError:
                # Not JSON, return text
                return text

        except OSError as e:
            logger.writeError(f"Failed to read response: {e}")
            raise VspRestApiError(f"Failed to read response: {e}") from e

    def delete_session(self, connection_info, session_id, token=None):
        try:
            end_point = DELETE_SESSION.format(session_id)
            method = "DELETE"
            self._make_request(
                connection_info, method, end_point, token, data=None,
                _deleting_session=True,
            )
            with self._state_lock:
                if self.token_to_session_id_map.get(token) == session_id:
                    self.token_to_session_id_map.pop(token, None)
                    self.token_to_connection_info_map.pop(token, None)
                    for key, current in list(self.current_sessions.items()):
                        if current == token:
                            self.current_sessions.pop(key, None)
            return True
        except Exception as e:
            logger.writeError(
                f"Issue in discarding session {session_id}: {e}"
            )
            return False

    def discard_sessions(self):
        logger.writeDebug("SessionManager - discard_sessions called.")
        success = True
        with self._state_lock:
            sessions = [
                (token, session_id, self.token_to_connection_info_map.get(token))
                for token, session_id in self.token_to_session_id_map.items()
            ]
        for k, v, conn_info in sessions:
            if conn_info is None:
                success = False
                logger.writeError(
                    f"Cannot discard session {v}: connection information is unavailable."
                )
                continue
            with self._connection_lock(conn_info):
                with self._state_lock:
                    if self.token_to_session_id_map.get(k) != v:
                        continue
                if self.delete_session(conn_info, v, k):
                    logger.writeDebug(
                        f"Successfully discarded session. session_id = {v} token = {mask_token(k)}"
                    )
                else:
                    success = False
        with self._state_lock:
            return success and not self.token_to_session_id_map

    def delete_user_session(self, connection_info, session_id, token=None, force=None):
        try:
            end_point = DELETE_SESSION.format(session_id)
            method = "DELETE"
            payload = None
            if force is not None:
                payload = {"force": force}
            self._make_request(connection_info, method, end_point, token, data=payload)
        except Exception as e:
            logger.writeDebug(
                f"Issue in deleting user created session. session_id = {session_id}"
            )
            raise e
