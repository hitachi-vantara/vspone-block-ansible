from __future__ import absolute_import, division, print_function
__metaclass__ = type

import logging
import os
import sys
import configparser
import ast
import inspect
import uuid
import logging.config
import logging.handlers
import re
import json
from collections.abc import Mapping

try:
    pass
except ImportError:
    pass

from time import gmtime, strftime

try:
    from .hv_messages import MessageID
    from .ansible_common import get_ansible_home_dir
    from .ansible_common_constants import (
        ANSIBLE_LOG_PATH,
        LOGFILE_NAME,
        LOGGER_LEVEL,
        ROOT_LEVEL,
        AUDIT_LOGFILE_NAME,
        ENABLE_AUDIT_LOG,
    )

    HAS_MESSAGE_ID = True
except ImportError:
    from .ansible_common import get_ansible_home_dir

    HAS_MESSAGE_ID = False

UUID = ""
SENSITIVE_LOG_VALUE = re.compile(
    r"""(?ix)
    (?P<prefix>
        (?<![A-Za-z0-9_.-])
        ["']?
        [A-Za-z0-9_.-]*
        (?:
            password|passwd|passphrase|secret|token|authorization|credential|
            community|communitie|
            (?:private|client|api|access|auth|authentication|priv|privacy|encryption)[_-]?key
        )
        s?(?:[_-]?[0-9]+)?
        ["']?\s*[:=]\s*
    )
    (?P<value>
        "(?:\\.|[^"\\])*"
        |'(?:\\.|[^'\\])*'
        |\[[^\[\]{}]*\]
        |\([^(){}]*\)
        |(?:basic|bearer|session)\s+[^\s,}\]]+
        |[^\s,}\]]+
    )
    """
)
# SNMP v3 calls its encryption secret just "key", so match it only inside an
# encryption block, or alone on a line of pretty-printed JSON.
SENSITIVE_LOG_ENCRYPTION_KEY = re.compile(
    r"""(?imx)
    (?P<prefix>
        (?:
            encryption["']?\s*[:=]\s*[A-Za-z0-9_.]*[({][^{}()]*?(?<![A-Za-z0-9_-])["']?
            |^\s*["']
        )
        key["']?\s*[:=]\s*
    )
    (?P<value>
        "(?:\\.|[^"\\])*"
        |'(?:\\.|[^'\\])*'
        |[^\s,)}\]]+
    )
    """
)
SENSITIVE_LOG_KEY_PARTS = (
    "password",
    "passwd",
    "passphrase",
    "secret",
    "token",
    "authorization",
    "credential",
    "community",
    "communities",
    "privatekey",
    "clientkey",
    "apikey",
    "accesskey",
    "sessionkey",
    "authkey",
    "authenticationkey",
    "privkey",
    "privacykey",
    "encryptionkey",
    "basicauth",
    "authheader",
)
PLAYBOOK_REFERENCE = re.compile(r"""^["']?\{\{[\w\s.\[\]|-]+\}\}["']?$""")
PLAYBOOK_FILE_PATH = re.compile(r"""^["']?(?:~|\.{1,2})?/[\w./ -]+["']?(?:\s+\#.*)?$""")
PLAYBOOK_PLAIN_VALUES = ("true", "false", "yes", "no", "null", "~")
PLAYBOOK_KEY_LINE = re.compile(
    r"""^(?P<lead>\s*(?:\#\s*)?(?:-\s+)*)(?P<key>["']?[A-Za-z0-9_.-]+["']?)\s*:(?P<value>\s.*|)$"""
)


def _is_sensitive_key(key, parent_key=None):
    normalized_key = re.sub(r"[^a-z0-9]", "", str(key).lower())
    return (
        any(part in normalized_key for part in SENSITIVE_LOG_KEY_PARTS)
        or normalized_key in {"auth", "authentication"}
        or (normalized_key == "key" and str(parent_key).lower() == "encryption")
    )


def redact_sensitive_text(value, keep_references=False):
    def replace(match):
        secret = match.group("value")
        if keep_references and PLAYBOOK_REFERENCE.match(secret):
            return match.group(0)
        quote = secret[0] if secret[:1] in ("'", '"') else ""
        replacement = f"{quote}<redacted>{quote}"
        return match.group("prefix") + replacement

    text = SENSITIVE_LOG_VALUE.sub(replace, str(value))
    return SENSITIVE_LOG_ENCRYPTION_KEY.sub(replace, text)


def _redact_secret(value):
    if isinstance(value, Mapping):
        return redact_sensitive_data(value)
    if isinstance(value, (list, tuple)):
        return [_redact_secret(item) for item in value]
    return "<redacted>"


def redact_sensitive_data(value, parent_key=None):
    if isinstance(value, Mapping):
        return {
            key: (
                _redact_secret(item)
                if _is_sensitive_key(key, parent_key)
                else redact_sensitive_data(item, key)
            )
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [redact_sensitive_data(item, parent_key) for item in value]

    if isinstance(value, (bytes, bytearray, memoryview)):
        try:
            value = bytes(value).decode("utf-8")
        except UnicodeDecodeError:
            return "[BINARY DATA OMITTED]"

    if isinstance(value, str):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError:
            return redact_sensitive_text(value)
        return json.dumps(redact_sensitive_data(parsed), ensure_ascii=False)

    return value


def copy_redacted_log_file(source, destination):
    with open(source, "r", encoding="utf-8", errors="replace", newline="") as src:
        with open(destination, "w", encoding="utf-8", newline="") as dst:
            for line in src:
                dst.write(redact_sensitive_text(line))


def redact_playbook_lines(lines):
    """Yield playbook lines with literal secrets hidden.

    Variable references such as "{{ vault_password }}" are kept because they are
    needed for troubleshooting and hold no secret. The file is handled as text so
    that comments and files with invalid YAML are covered too.
    """
    secret_column = None  # Column of the sensitive key that owns the nested lines.
    is_multiline_text = False
    for line in lines:
        body = line.rstrip("\r\n")
        ending = line[len(body):]
        text = body.lstrip()
        column = len(body) - len(text)
        marker = "- " if text.startswith("- ") else ""
        match = PLAYBOOK_KEY_LINE.match(body)

        if secret_column is not None and text:
            is_nested = column > secret_column or (
                marker and column == secret_column and not is_multiline_text
            )
            if not is_nested:
                secret_column = None
            elif is_multiline_text:
                yield f"{body[:column]}<redacted>{ending}"
                continue
            elif not match:
                item = text[len(marker):].strip()
                if text.startswith("#") or PLAYBOOK_REFERENCE.match(item):
                    yield line
                else:
                    yield f'{body[:column]}{marker}"<redacted>"{ending}'
                continue

        key = match.group("key").strip("\"'").lower() if match else ""
        if not (match and (key == "key" or _is_sensitive_key(key))):
            yield redact_sensitive_text(body, keep_references=True) + ending
            continue

        value = match.group("value").strip()
        is_file_path = key.endswith(("client_key", "_path")) and (
            PLAYBOOK_FILE_PATH.match(value)
        )
        if (
            is_file_path
            or PLAYBOOK_REFERENCE.match(value)
            or value.lower() in PLAYBOOK_PLAIN_VALUES
        ):
            yield line
            continue

        secret_column = len(match.group("lead"))
        is_multiline_text = bool(value) and not value.startswith("#")
        if is_multiline_text:
            yield f'{match.group("lead")}{match.group("key")}: "<redacted>"{ending}'
        else:
            yield line


def copy_redacted_playbook(source, destination):
    with open(source, "r", encoding="utf-8", errors="replace", newline="") as src:
        with open(destination, "w", encoding="utf-8", newline="") as dst:
            dst.writelines(redact_playbook_lines(src))


class SensitiveDataFilter(logging.Filter):
    def filter(self, record):
        record.msg = redact_sensitive_text(record.getMessage())
        record.args = ()
        return True


class UuidInjectFilter(logging.Filter):
    """Ensure every LogRecord has a uuid field."""

    def __init__(self, default_uuid=None):
        super().__init__()
        self.default_uuid = default_uuid or str(uuid.uuid4())

    def filter(self, record):
        if not hasattr(record, "uuid"):
            record.uuid = UUID or self.default_uuid
        return True


def setup_logging(logger, audit_logger):
    # Generate a UUID
    global UUID
    unique_id = str(uuid.uuid4())
    UUID = unique_id
    # Define the log directory and ensure it exists
    os.makedirs(ANSIBLE_LOG_PATH, exist_ok=True)

    # Define the log file path
    log_file = os.path.join(ANSIBLE_LOG_PATH, LOGFILE_NAME)  # nosec
    audit_log_file = os.path.join(ANSIBLE_LOG_PATH, AUDIT_LOGFILE_NAME)  # nosec

    # Custom formatter to include uuid
    class CustomFormatter(logging.Formatter):
        def __init__(self, fmt=None, datefmt=None):
            super().__init__(fmt, datefmt)

        def format(self, record):
            if not hasattr(record, "uuid"):
                record.uuid = UUID
            return super().format(record)

    # Logging configuration dictionary
    logging_config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            # Safe formatter (uuid injected via filter/formatter)
            "logfileformatter": {
                "format": "%(asctime)s - %(levelname)s - %(uuid)s - %(message)s"
            },
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "level": "INFO",
                "formatter": "logfileformatter",
                "stream": "ext://sys.stderr",
            },
        },
        "loggers": {
            "": {"level": ROOT_LEVEL, "handlers": ["console"]},  # root logger
            "hv_logger": {
                "level": LOGGER_LEVEL,
                "handlers": ["console"],
                "propagate": False,
            },
        },
    }

    # Apply the logging configuration
    logging.config.dictConfig(logging_config)

    # Manually add RotatingFileHandler to the loggers
    log_handler = logging.handlers.RotatingFileHandler(
        log_file, mode="a", maxBytes=5242880, backupCount=20
    )
    audit_log_handler = logging.handlers.RotatingFileHandler(
        audit_log_file, mode="a", maxBytes=5242880, backupCount=20
    )

    # Create the custom formatter
    formatter = CustomFormatter(
        fmt=logging_config["formatters"]["logfileformatter"]["format"]
    )
    # Use the custom formatter
    log_handler.setFormatter(formatter)
    audit_log_handler.setFormatter(formatter)

    # Apply custom formatter to existing console handlers
    for handler in logging.getLogger().handlers:
        handler.setFormatter(formatter)

    for handler in logging.getLogger("hv_logger").handlers:
        handler.setFormatter(formatter)

    # Inject UUID into all records
    uuid_filter = UuidInjectFilter()
    sensitive_data_filter = SensitiveDataFilter()
    log_handler.addFilter(uuid_filter)
    audit_log_handler.addFilter(uuid_filter)
    log_handler.addFilter(sensitive_data_filter)
    audit_log_handler.addFilter(sensitive_data_filter)
    logging.getLogger().addFilter(uuid_filter)
    logging.getLogger().addFilter(sensitive_data_filter)
    logger.addFilter(uuid_filter)
    logger.addFilter(sensitive_data_filter)
    audit_logger.addFilter(uuid_filter)
    audit_logger.addFilter(sensitive_data_filter)

    # Add the handler to the root logger
    root_logger = logging.getLogger()
    root_logger.addHandler(log_handler)

    logger.addHandler(log_handler)
    if ENABLE_AUDIT_LOG:
        audit_logger.addHandler(audit_log_handler)
    for handler in set(
        logging.getLogger().handlers
        + logger.handlers
        + audit_logger.handlers
    ):
        handler.addFilter(sensitive_data_filter)


class Log:

    logger = None
    module_name = None
    audit_logger = None
    printed_uuid = None

    @staticmethod
    def getHomePath():

        # example: "/opt/hitachivantara/ansible"

        path = os.getenv("HV_STORAGE_MGMT_PATH")

        if path is None:
            path = get_ansible_home_dir()

        if Log.logger:
            msg = "getHomePath={0}".format(path)
            # Log.logger.debug(msg)

        return path

    @staticmethod
    def getLogPath():
        path = os.getenv("HV_STORAGE_MGMT_VAR_LOG_PATH")  # example: "/var/log"

        if Log.logger:
            msg = "getHomePath={0}".format(path)
            Log.logger.debug(msg)

        return path

    def __init__(self, name=None):
        if not Log.logger:

            Log.logger = logging.getLogger("hv_logger")
            Log.audit_logger = logging.getLogger("hv_audit_logger")
            setup_logging(Log.logger, Log.audit_logger)

            self.logger = Log.logger
            self.audit_logger = Log.audit_logger
            self.logger.propagate = False
            self.audit_logger.propagate = False
            if ENABLE_AUDIT_LOG:
                self.audit_logger.info(
                    f'{"=" * 15} Starting Audit log with UUID: {UUID} {"=" * 15}'
                )
        self.loadMessageIDs()

    def get_previous_frame_info(self):
        frame = inspect.currentframe()
        outer_frames = inspect.getouterframes(frame)
        if len(outer_frames) > 2:
            # Get the previous frame (two levels up)
            previous_frame = outer_frames[2]
            frame_info = {
                "filename": os.path.basename(previous_frame.filename),
                "funcName": previous_frame.function,
                "lineno": previous_frame.lineno,
            }
            return frame_info
        return None

    def ensure_log_dirs(self, config_file):
        config = configparser.ConfigParser()
        config.read(config_file)

        # Iterate through handlers to find FileHandlers
        for section in config.sections():
            if (
                section.startswith("handler_")
                and config[section]["class"] == "handlers.RotatingFileHandler"
            ):
                # Extract the file path from the args parameter
                args = config.get(section, "args")
                # args is expected to be a string representation of a tuple, e.g., "('logs/app.log', 'a')"
                try:
                    log_file_path = ast.literal_eval(args)[
                        0
                    ]  # Use ast.literal_eval to safely parse the args tuple
                    log_dir = os.path.dirname(log_file_path)
                    os.makedirs(log_dir, exist_ok=True)
                except (ValueError, SyntaxError):
                    raise ValueError(f"Error parsing log file path from args: {args}")

    def writeException(self, exception, messageID=None, *args):
        if isinstance(exception, Exception) is True and messageID is None:
            message = str(
                exception
            )  # if not isinstance(exception, AttributeError) else exception.message
            message = "ErrorType={0}. Message={1}".format(type(exception), message)
        else:
            messageID = self.getMessageIDString(messageID, "E", "ERROR")
            if args:
                messageID = messageID.format(*args)
            message = strftime("%Y-%m-%d %H:%M:%S {} {}", gmtime()).format(
                messageID, exception
            )
        self.logger.error(message)

    def writeAMException(self, messageID, *args):

        messageID = self.getMessageIDString(messageID, "E", "ERROR")
        if args:
            messageID = messageID.format(*args)
        msg = "MODULE {0}".format(messageID)
        self.logger.error(msg)

    def addHandler(self):
        handler = logging.StreamHandler(sys.stderr)
        handler.setFormatter(
            logging.Formatter(
                "%(asctime)s - %(levelname)-10s - %(funcName)s - %(message)s"
            )
        )
        handler.setLevel(10)
        self.logger.addHandler(handler)

    def loadMessageIDs(self):
        if Log.getHomePath() is not None:
            resources = os.path.join(Log.getHomePath(), "/messages.properties")
        else:
            resources = "/opt/hitachivantara/ansible/messages.properties"
        self.messageIDs = {}
        if os.path.exists(resources):
            with open(resources) as file:
                for line in file.readlines():
                    key, value = line.split("=")
                    self.messageIDs[key.strip()] = value.strip()

    def getMessageIDString(self, messageID, charType, strType):
        if HAS_MESSAGE_ID and isinstance(messageID, MessageID):
            return "[{0}56{1:06X}] {2}".format(
                charType,
                messageID.value,
                self.messageIDs.get(messageID.name, messageID.name),
            )
        else:
            return messageID

    def writeParam(self, messageID, *args):
        if args:
            messageID = messageID.format(*args)
        msg = "PARAM: " + messageID
        self.logger.info(msg)

    def writeAudit(self, messageID, *args):
        if args:
            messageID = messageID.format(*args)
        self.audit_logger.info(messageID)

    def writeInfo(self, messageID, *args):
        frame_info = self.get_previous_frame_info()
        if args:
            messageID = messageID.format(*args)
        msg = (
            f"{frame_info['filename']} - {frame_info['funcName']} - {frame_info['lineno']} - {messageID}"
            if frame_info
            else messageID
        )
        self.logger.info(msg)

    def writeDebug(self, messageID, *args):
        frame_info = self.get_previous_frame_info()
        if args:
            messageID = messageID.format(*args)
        msg = (
            f"{frame_info['filename']} - {frame_info['funcName']} - {frame_info['lineno']} - {messageID}"
            if frame_info
            else messageID
        )
        self.logger.debug(msg)

    def writeError(self, messageID, *args):
        frame_info = self.get_previous_frame_info()
        messageID = self.getMessageIDString(messageID, "E", "ERROR")
        if args:
            messageID = messageID.format(*args)
        msg = (
            f"{frame_info['filename']} - {frame_info['funcName']} - {frame_info['lineno']} - {messageID}"
            if frame_info
            else messageID
        )
        self.logger.error(msg)

    def writeWarning(self, messageID, *args):
        frame_info = self.get_previous_frame_info()
        messageID = self.getMessageIDString(messageID, "W", "WARN")
        if args:
            messageID = messageID.format(*args)
        msg = (
            f"{frame_info['filename']} - {frame_info['funcName']} - {frame_info['lineno']} - {messageID}"
            if frame_info
            else messageID
        )
        self.logger.warning(msg)

    def writeEnter(self, messageID, *args):
        if args:
            messageID = messageID.format(*args)
        msg = "ENTER: " + messageID
        self.logger.info(msg)

    def writeEnterModule(self, messageID, *args):
        if args:
            messageID = messageID.format(*args)
        msg = "ENTER MODULE: " + messageID
        self.logger.info(msg)

    def writeEnterSDK(self, messageID, *args):
        if args:
            messageID = messageID.format(*args)
        msg = "ENTER SDK: " + messageID
        self.logger.info(msg)

    def writeExit(self, messageID, *args):
        if args:
            messageID = messageID.format(*args)
        msg = "EXIT: " + messageID
        self.logger.info(msg)

    def writeExitSDK(self, messageID, *args):
        if args:
            messageID = messageID.format(*args)
        msg = "EXIT SDK: " + messageID
        self.logger.info(msg)

    def writeExitModule(self, messageID, *args):
        if args:
            messageID = messageID.format(*args)
        msg = "EXIT MODULE: " + messageID
        self.logger.info(msg)

    def writeErrorModule(self, messageID, *args):
        messageID = self.getMessageIDString(messageID, "E", "ERROR")

        if args:
            messageID = messageID.format(*args)

        msg = "MODULE " + messageID
        self.logger.error(msg)

    def writeErrorSDK(self, messageID, *args):
        messageID = self.getMessageIDString(messageID, "E", "ERROR")

        if args:
            messageID = messageID.format(*args)

        msg = "SDK " + messageID
        self.logger.error(msg)

    def writeException1(self, exception, messageID, *args):
        messageID = self.getMessageIDString(messageID, "E", "ERROR")

        if args:
            messageID = messageID.format(*args)

        message = strftime("%Y-%m-%d %H:%M:%S {} {}", gmtime()).format(
            messageID, exception
        )
        self.logger.error(messageID)
