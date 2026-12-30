from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import json
import math
import re
from threading import TIMEOUT_MAX
from http.client import responses

try:
    from ..common.hv_log import Log
except ImportError:
    from common.hv_log import Log


logger = Log()


def get_retry_delay(error, retry_attempt, base_delay=1, max_delay=30):
    headers = getattr(error, "headers", None)
    retry_after = headers.get("Retry-After") if headers is not None else None
    if retry_after is None and hasattr(error, "getheader"):
        retry_after = error.getheader("Retry-After")

    if retry_after is not None:
        try:
            delay = float(retry_after)
            if not math.isfinite(delay) or not 0 <= delay <= TIMEOUT_MAX:
                raise ValueError("Retry-After is outside the supported wait range")
            return delay
        except (TypeError, ValueError, OverflowError):
            try:
                retry_at = parsedate_to_datetime(retry_after)
                if retry_at.tzinfo is None:
                    retry_at = retry_at.replace(tzinfo=timezone.utc)
                delay = max(
                    0, (retry_at - datetime.now(timezone.utc)).total_seconds()
                )
                if delay > TIMEOUT_MAX:
                    raise ValueError("Retry-After date is outside the supported wait range")
                return delay
            except (AttributeError, TypeError, ValueError, OverflowError):
                logger.writeDebug(
                    "Invalid Retry-After header; using exponential backoff."
                )

    return min(base_delay * (2 ** max(0, retry_attempt - 1)), max_delay)


def http_error_message(error):
    """Read an HTTP error once, retaining its status even for non-JSON bodies."""
    status = getattr(error, "code", getattr(error, "status", "unknown"))
    reason = getattr(error, "reason", None) or responses.get(status, "Request failed")
    prefix = f"HTTP Error {status}: {reason}"
    try:
        content = error.read(8192)
    except (OSError, ValueError) as read_error:
        return f"{prefix}; unable to read error response ({read_error})"
    text = (
        content.decode("utf-8", errors="replace")
        if isinstance(content, bytes) else str(content)
    )
    try:
        body = json.loads(text)
    except (ValueError, TypeError):
        body = None
    if isinstance(body, dict):
        details = [
            str(body[key]) for key in (
                "errorCode", "messageId", "message", "errorMessage", "cause", "solution"
            )
            if body.get(key)
        ]
        # Do not include arbitrary JSON fields, such as credentials or tokens.
        text = " ".join(details) or str(getattr(error, "reason", "Request failed"))
    text = re.sub(
        r"(?i)(authorization\s*[:=]\s*(?:Session|Bearer)\s+)\S+",
        r"\1[REDACTED]",
        text,
    )
    text = re.sub(
        r'(?i)("?(?:token|password|authorization)"?\s*[:=]\s*)("[^"]*"|\S+)',
        r"\1[REDACTED]",
        text,
    )
    detail = text.strip() or str(getattr(error, "reason", "Request failed"))
    return f"{prefix}; {detail[:2000]}"
