from abc import ABC, abstractmethod
import json
from .record import LogRecord

class BaseFormatter(ABC):
    @abstractmethod
    def format(self, record: LogRecord) -> str:
        """LogRecord nesnesini string fotmata çevirir"""
        pass

class TextFormatter(BaseFormatter):
    def format(self, record: LogRecord) -> str:
        time_str = record.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        return f"[{time_str}] [{record.level.name}] [{record.logger_name}] - {record.message}"

class JsonFormatter(BaseFormatter):
    def format(self, record: LogRecord) -> str:
        payload= {
            "timestamp": record.timestamp.isoformat(),
            "level": record.level.name,
            "logger": record.logger_name,
            "message": record.message,
            **record.extra
        }
        return json.dumps(payload, ensure_ascii=False)