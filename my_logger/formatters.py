from abc import ABC, abstractmethod
from datetime import datetime, date
import json
import math
from types import MappingProxyType
from typing import Any
from .record import LogRecord

_RESERVED_FIELDS = {"timestamp", "level", "logger", "message"}


class BaseFormatter(ABC):
    @abstractmethod
    def format(self, record: LogRecord) -> str:
        """LogRecord nesnesini string formata çevirir"""
        pass

class TextFormatter(BaseFormatter):
    def format(self, record: LogRecord) -> str:
        time_str = record.timestamp.isoformat(timespec="seconds")
        safe_message = str(record.message).replace("\r", "\\r").replace("\n", "\\n")
        return f"[{time_str}] [{record.level.name}] [{record.logger_name}] - {safe_message}"

class JsonFormatter(BaseFormatter):
    @staticmethod
    def _sanitize(value: Any) -> Any:
        if isinstance(value, float) and not math.isfinite(value):
            return str(value)
        if isinstance(value, datetime):
            aware_dt = value if value.tzinfo is not None else value.astimezone()
            return aware_dt.isoformat()
        if isinstance(value, date):
            return value.isoformat()
        if isinstance(value, (dict, MappingProxyType)):
            return {str(k): JsonFormatter._sanitize(v) for k, v in value.items()}
        if isinstance(value, (list, tuple, set, frozenset)):
            return [JsonFormatter._sanitize(v) for v in value]
        return value

    def format(self, record: LogRecord) -> str:
        sanitized_extra = self._sanitize(record.extra) if record.extra else {}
        safe_extra = {k: v for k, v in sanitized_extra.items() if k not in _RESERVED_FIELDS}
        payload= {
            "timestamp": record.timestamp.isoformat(),
            "level": record.level.name,
            "logger": record.logger_name,
            "message": record.message,
            **safe_extra,
        }
        return json.dumps(payload, ensure_ascii=False, allow_nan=False, default=str)