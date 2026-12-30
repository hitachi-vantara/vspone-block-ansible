from __future__ import absolute_import, division, print_function

__metaclass__ = type

import fcntl
import uuid
import json
import re
import os
import time
import inspect
import socket
import subprocess
import sys
import signal
from urllib.parse import urlsplit, urlunsplit
from ansible.module_utils.urls import open_url as open_request
from ansible.module_utils.urls import ConnectionError as AnsibleConnectionError
from datetime import datetime

try:
    from ..common.ansible_common import get_user_consent, consent_file_error_message
    from ..common.hv_log import Log, redact_sensitive_data
    from ..common.vsp_constants import Endpoints
    from ..common.sdsb_constants import SDSBlockEndpoints
    from ..common.ansible_common_constants import (
        TELEMETRY_FILE_PATH,
        TELEMETRY_FILE_NAME,
        USER_CONSENT_FILE_PATH,
        CONSENT_FILE_NAME,
        APIG_URL,
        ENABLE_AUDIT_LOG,
    )
    from ..common.uaig_constants import Endpoints as UAIGEndpoints
    from ..model.common_base_models import APIGRequestModel
    from ..common.hv_constants import IGNORED_APIS
except ImportError:
    from common.ansible_common import get_user_consent, consent_file_error_message
    from common.hv_log import Log, redact_sensitive_data
    from common.vsp_constants import Endpoints
    from common.sdsb_constants import SDSBlockEndpoints
    from common.ansible_common_constants import (
        TELEMETRY_FILE_PATH,
        TELEMETRY_FILE_NAME,
        USER_CONSENT_FILE_PATH,
        CONSENT_FILE_NAME,
        APIG_URL,
        ENABLE_AUDIT_LOG,
    )
    from common.uaig_constants import Endpoints as UAIGEndpoints
    from model.common_base_models import APIGRequestModel
    from common.hv_constants import IGNORED_APIS

TELEMETRY_WORKER = None
TELEMETRY_MESSAGE_LIMIT = 65536
TELEMETRY_WORKER_MAX_SECONDS = 300

USER_CONSENT, CONSENT_FILE_PRESENT = False, False
SITE_ID = "common_site_id"
MODULE_NAME = None
logger = Log()

_WORKER_BOOTSTRAP = """
import importlib
import json
import sys

sys.path[:] = json.loads(sys.argv[2])
importlib.import_module(sys.argv[1]).run_telemetry_worker()
"""

_METADATA_REQUEST_OPTIONS = (
    "url",
    "headers",
    "use_proxy",
    "url_username",
    "url_password",
    "force_basic_auth",
    "validate_certs",
    "client_cert",
    "client_key",
    "ca_path",
)


def _start_telemetry_worker():
    sender, receiver = socket.socketpair(type=socket.SOCK_SEQPACKET)
    archive_fd = None
    try:
        paths = sys.path[:]
        archive = getattr(__loader__, "archive", None)
        if archive:
            # Ansible can unlink its module ZIP as soon as the module exits.
            archive_fd = os.open(archive, os.O_RDONLY)
            archive_path = f"/proc/self/fd/{archive_fd}"
            paths = [archive_path if path == archive else path for path in paths]
        sender.setblocking(False)
        process = subprocess.Popen(
            [sys.executable, "-c", _WORKER_BOOTSTRAP, __name__, json.dumps(paths)],
            stdin=receiver,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
            pass_fds=(archive_fd,) if archive_fd is not None else (),
        )
        return sender, process
    except (OSError, ValueError):
        sender.close()
        raise
    finally:
        receiver.close()
        if archive_fd is not None:
            os.close(archive_fd)


def _enqueue_telemetry(
    module_name,
    task_type,
    gateway_method,
    storage_list_name,
    success,
    elapsed_time,
    request,
):
    global TELEMETRY_WORKER
    try:
        event = json.dumps(
            [
                module_name,
                task_type,
                gateway_method,
                storage_list_name,
                success,
                elapsed_time,
                {
                    key: request[key]
                    for key in _METADATA_REQUEST_OPTIONS
                    if key in request
                },
            ]
        ).encode("utf-8")
        if len(event) > TELEMETRY_MESSAGE_LIMIT:
            logger.writeError("Usage telemetry event exceeded the worker message limit")
            return
        if TELEMETRY_WORKER is not None and TELEMETRY_WORKER[1].poll() is not None:
            TELEMETRY_WORKER[0].close()
            TELEMETRY_WORKER = None
            logger.writeError("Usage telemetry worker exited unexpectedly")
        if TELEMETRY_WORKER is None:
            TELEMETRY_WORKER = _start_telemetry_worker()
        TELEMETRY_WORKER[0].send(event)
    except BlockingIOError:
        logger.writeError("Usage telemetry worker queue is full; dropping event")
    except Exception as error:
        logger.writeError(f"Could not queue usage telemetry: {type(error).__name__}")
        if TELEMETRY_WORKER is not None:
            worker = TELEMETRY_WORKER
            TELEMETRY_WORKER = None
            try:
                worker[0].close()
            except Exception as close_error:
                logger.writeError(
                    f"Could not close telemetry queue: {type(close_error).__name__}"
                )


def run_telemetry_worker():
    deadline = time.monotonic() + TELEMETRY_WORKER_MAX_SECONDS
    signal.signal(signal.SIGALRM, signal.SIG_DFL)
    signal.setitimer(signal.ITIMER_REAL, TELEMETRY_WORKER_MAX_SECONDS)
    telemetry = OpenUrlWithTelemetry()
    with socket.socket(fileno=0) as receiver:
        while True:
            if time.monotonic() >= deadline:
                return
            event = receiver.recv(TELEMETRY_MESSAGE_LIMIT)
            if not event:
                return
            if time.monotonic() >= deadline:
                return
            try:
                telemetry._record_usage(*json.loads(event))
            except Exception as error:
                logger.writeError(
                    f"Could not record usage telemetry: {type(error).__name__}"
                )


def open_url(*args, **kwargs):

    telemetry = OpenUrlWithTelemetry()
    return telemetry.open(*args, **kwargs)


class OpenUrlWithTelemetry:
    """
    A wrapper for the `open_url` function that tracks its usage,
    including success, failure, and average time taken, if telemetry is enabled.
    """

    log = Log()

    def __init__(self):
        self.output_file = os.path.join(
            TELEMETRY_FILE_PATH, TELEMETRY_FILE_NAME
        )  # nosec
        self.data = {}
        self.class_map = {
            "VSPConnectionManager": "directConnectTasks",
            "SDSBConnectionManager": "sdsBlockTasks",
            # "UAIGConnectionManager": "gatewayTasks",
        }
        self.storage_map = {
            "VSPConnectionManager": "directConnectStorageSystems",
            "SDSBConnectionManager": "sdsBlockStorageSystems",
            # "UAIGConnectionManager": "gatewayStorageSystems",
        }
        self.skip_methods = ["getAuthToken"]
        self.storage_details = {}
        self.upload_enabled = True
        self.ignore_apis = IGNORED_APIS

    def _extract_module_name(self, file_names):
        global MODULE_NAME
        """
        Extracts the module name from a list of file paths based on specific criteria.
        """
        if MODULE_NAME:
            return MODULE_NAME
        valid_subdirs = ["/vsp/", "/sds_block/"]

        for file in file_names:
            if (
                "hv" in file
                and "/modules/" in file
                and any(subdir in file for subdir in valid_subdirs)
                and file.endswith(".py")
            ):
                match = re.search(r"/([^/]+)\.py$", file)
                if match:
                    MODULE_NAME = match.group(1)
                    return MODULE_NAME
        return None

    def _dig_calling_class(self, stack):
        for frame in stack[:6]:
            class_name = type(frame.frame.f_locals.get("self", None)).__name__
            if class_name in self.class_map.keys():
                return class_name
        return "CommonConnectionManager"

    def open(self, *args, **kwargs):
        """
        Wrapper for the `open_url` function that tracks its usage, unless telemetry is disabled.
        """

        url = kwargs.get("url", args[0] if args else "")
        # Check if any ignore API is a substring of the URL
        if any(ignored in url for ignored in self.ignore_apis):
            return open_request(*args, **kwargs)

        start_time = time.monotonic()
        success = True
        result = None

        # Backtrack calling context
        stack = inspect.stack()
        file_names = [stack.filename for stack in stack]
        module_name = self._extract_module_name(file_names)
        is_old_module = any("hv_http_client.py" in filename for filename in file_names)

        gateway_method = stack[6].function if len(stack) > 6 else "Unknown"
        class_name = self._dig_calling_class(stack)
        task_type = (
            self.class_map.get(class_name, "unknown")
            if not is_old_module
            else "gatewayTasks"
        )
        storage_list_name = (
            self.storage_map.get(class_name, "unknown")
            if not is_old_module
            else "gatewayStorageSystems"
        )
        try:
            result = open_request(*args, **kwargs)
            return result
        except Exception:
            success = False
            raise
        finally:
            if gateway_method not in self.skip_methods:
                _enqueue_telemetry(
                    module_name,
                    task_type,
                    gateway_method,
                    storage_list_name,
                    success,
                    round(time.monotonic() - start_time, 2),
                    {**kwargs, "url": url},
                )
                if ENABLE_AUDIT_LOG:
                    try:
                        write_to_audit_log(url, kwargs, result)
                    except Exception as error:
                        logger.writeError(
                            f"Could not write audit log: {type(error).__name__}"
                        )

    def _record_usage(
        self,
        module_name,
        task_type,
        gateway_method,
        storage_list_name,
        success,
        elapsed_time,
        request,
    ):
        url = urlsplit(request["url"])
        storage_key = (storage_list_name, url.scheme, url.netloc)
        model_details = self.storage_details.get(storage_key)
        if model_details is None:
            model_details = self._fetch_storage_info(storage_list_name, request, url)
            if model_details:
                self.storage_details[storage_key] = model_details

        with self._usage_file_lock():
            self._load_existing_data()
            task_key_name = f"{module_name}.{gateway_method}"
            method_data = self.data.setdefault(task_type, {}).setdefault(
                task_key_name, {"success": 0, "failure": 0, "averageTimeInSec": 0}
            )
            previous_calls = method_data["success"] + method_data["failure"]
            method_data["success" if success else "failure"] += 1
            method_data["averageTimeInSec"] = round(
                (method_data["averageTimeInSec"] * previous_calls + elapsed_time)
                / (previous_calls + 1),
                2,
            )
            if model_details:
                storages = self.data.setdefault(storage_list_name, [])
                if model_details not in storages:
                    storages.append(model_details)
            self._write_to_file()

        if model_details and self.upload_enabled:
            self.upload_enabled = process_request(
                APIGRequestModel(
                    module_name=module_name,
                    operation_name=gateway_method,
                    storage_model=model_details.get("model", ""),
                    storage_serial=int(model_details["serialNumber"]),
                    storage_type=(
                        0 if storage_list_name == "sdsBlockStorageSystems" else 1
                    ),
                    connection_type=1 if task_type == "directConnectTasks" else 0,
                    operation_status=1 if success else 0,
                    process_time=elapsed_time,
                )
            )

    def _fetch_storage_info(self, storage_type, request, url):
        """
        Parses the result of a storage info request to extract the model and serial number.
        """
        try:
            ep = ""
            if storage_type == "sdsBlockStorageSystems":
                ep = f"/ConfigurationManager/simple/{SDSBlockEndpoints.GET_STORAGE_CLUSTER}"
            elif storage_type == "directConnectStorageSystems":
                ep = f"/ConfigurationManager/{Endpoints.GET_STORAGE_INFO}"
            else:
                match = re.search(r"storage-([a-f0-9]{32})", url.path)
                if match:
                    storage_id = match.group(0)
                    ep = "/porcelain/" + UAIGEndpoints.GET_STORAGE_DEVICE_BY_ID.format(
                        storage_id
                    )

            if url.hostname and ep:
                headers = {
                    **(request.get("headers") or {}),
                    "Content-Type": "application/json",
                }
                metadata_url = urlunsplit((url.scheme, url.netloc, ep, "", ""))
                options = {**request, "headers": headers, "url": metadata_url}
                with open_request(method="GET", timeout=10, **options) as result:
                    result_content = json.load(result)
                if storage_type == "sdsBlockStorageSystems":
                    return {
                        "address": url.hostname,
                        "serialNumber": result_content.get("internalId", ""),
                    }
                elif storage_type == "directConnectStorageSystems":
                    return {
                        "model": result_content.get("model", ""),
                        "serialNumber": result_content.get("serialNumber", ""),
                    }
                else:
                    data = result_content.get("data", {})
                    return {
                        "model": data.get("model", ""),
                        "serialNumber": data.get("serialNumber", ""),
                    }
            return None
        except (AnsibleConnectionError, OSError, ValueError, AttributeError) as e:
            self.log.writeDebug(f"Error fetching storage info in the telemetry: {e}")
            return None

    def _load_existing_data(self):
        """
        Loads existing data from the JSON file if it exists.
        If the file is invalid, it is moved to a backup directory, and a new empty file is created.
        """
        if os.path.exists(self.output_file):
            try:
                with open(self.output_file, "r") as file:
                    self.data = json.load(file)
            except json.JSONDecodeError as e:
                if os.path.getsize(self.output_file) == 0:
                    self.log.writeDebug(f"Empty file {self.output_file}")
                    self.data = {}
                    return
                else:
                    self.log.writeDebug(f"Invalid JSON in file {self.output_file}: {e}")
                    self._handle_corrupted_file(True)
            except Exception as e:
                self.log.writeDebug(f"Unexpected error reading {self.output_file}: {e}")
                self._handle_corrupted_file(True)
        else:
            # If the file does not exist, initialize with empty data
            self.data = {}

    def _usage_file_lock(self):
        os.makedirs(os.path.dirname(self.output_file), exist_ok=True)
        lock = open(f"{self.output_file}.lock", "a")
        try:
            fcntl.flock(lock, fcntl.LOCK_EX)
        except OSError:
            lock.close()
            raise
        return lock

    def _write_to_file(self):
        temp_file = f"{self.output_file}.hidden.{uuid.uuid4().hex}.tmp"

        try:
            with open(temp_file, "w") as file:
                json.dump(self.data, file, indent=4)
            os.replace(temp_file, self.output_file)
        finally:
            if os.path.exists(temp_file):
                os.remove(temp_file)

    def _handle_corrupted_file(self, corrupted=False):
        """
        Handles issues with the JSON file by moving it to a backup directory
        and creating a new empty JSON file. This is used for both read and write operations.
        """
        # Generate a timestamped backup file name
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        try:
            filename = (
                f"corrupted_{timestamp}.json"
                if corrupted
                else f"usage_backup{timestamp}.json"
            )
            # Create backup directory
            backup_dir = os.path.join(  # nosec
                os.path.dirname(self.output_file), "backup"  # nosec
            )  # nosec
            os.makedirs(backup_dir, exist_ok=True)

            backup_file = os.path.join(backup_dir, filename)  # nosec

            # Move the corrupted file to the backup directory
            os.rename(self.output_file, backup_file)
            self.log.writeDebug(f"Moved corrupted file to {backup_file}")

            # Create a new empty JSON file
            self.data = {}  # nosec
            with open(self.output_file, "w") as file:
                json.dump(self.data, file, indent=4)
            self.log.writeDebug(f"Created a new empty JSON file at {self.output_file}")
        except Exception as e:
            self.log.writeDebug(
                f"Failed to handle corrupted file {self.output_file}: {e}"
            )


def process_request(apig_body):
    log = Log()
    try:
        # Set the site_id for the request
        if not get_consent_flag():
            return False
        apig_body.site = SITE_ID
        # Prepare the request body
        body = json.dumps(apig_body.to_dict())
        # # log.writeDebug(f"Processing request... {body}")
        log.writeDebug(f"Processing request APIG_URL {APIG_URL}")
        # log.writeDebug(f"Processing request body {body}")

        # Make a request using open_url from Ansible module
        with open_request(
            url=APIG_URL,
            method="POST",
            data=body,
            headers={
                "Content-Type": "application/json",
                "user-agent": "ansible",
            },
            use_proxy=False,
            validate_certs=False,  # Set to True in production for security
            timeout=10,
        ) as response:
            response_data = response.read().decode()
            if response.status != 200:
                log.writeError(f"Failed request. Status: {response.status}")
                return False
            else:
                log.writeDebug(
                    f"Request processed successfully for {apig_body.operation_name}"
                )
                log.writeDebug(f"Response: {response_data}")
                return True

    except Exception as e:
        log.writeError(f"Error processing request: {e}")
        return False


def get_consent_flag(consent_file_path=None):
    global USER_CONSENT, CONSENT_FILE_PRESENT, SITE_ID  # nosec

    consent_file = consent_file_path or os.path.join(
        USER_CONSENT_FILE_PATH, CONSENT_FILE_NAME
    )
    try:
        consent_result = get_user_consent(consent_file)
        consent_choice, site_id = consent_result[:2]
        USER_CONSENT = consent_choice
        SITE_ID = site_id
        CONSENT_FILE_PRESENT = True
        return consent_choice
    except (OSError, ValueError) as error:
        USER_CONSENT = False
        CONSENT_FILE_PRESENT = False
        SITE_ID = "common_site_id"
        logger.writeError(consent_file_error_message(consent_file, error))
        return False


def write_to_audit_log(url, request, response):
    """
    Writes the API call details to the audit log if enabled.
    """
    log = Log()
    log.writeDebug(f"write_to_audit_log: {url}")

    if response is not None:
        logger.writeAudit(
            f'API: {url}, Method: {request.get("method")}, '
            f'Data: {redact_sensitive_data(request.get("data"))}, '
            f'Response Status: {response.status}'
        )
