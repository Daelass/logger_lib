from abc import ABC, abstractmethod
import sys
import threading
from .levels import LogLevel
from .record import LogRecord
from .formatters import BaseFormatter, TextFormatter

class BaseHandler(ABC):
    def __init__(self, level: LogLevel = LogLevel.DEBUG, formatter: BaseFormatter | None = None):
        self.level = level
        self.formatter = formatter or TextFormatter()
        self._lock = threading.Lock() # Thread güvenliği için

    def handle(self, record: LogRecord) -> None:
        if record.level >= self.level:
            formatted_msg = self.formatter.format(record)
            with self._lock:
                self.emit(formatted_msg)

    @abstractmethod
    def emit(self, formatted_message: str) -> None:
        """Biçimlendirilmiş mesajı fiziksel hedefe yazar."""
        pass

class ConsoleHandler(BaseHandler):
    def emit(self, formatted_message: str) -> None:
        sys.stdout.write(formatted_message + "\n")
        sys.stdout.flush()

class FileHandler(BaseHandler):
    def __init__(self, filepath: str, level: LogLevel = LogLevel.DEBUG, formatter: BaseFormatter | None = None):
        super().__init__(level, formatter)
        self.filepath = filepath

    def emit(self, formatted_message: str) -> None:
        with open(self.filepath, mode="a", encoding="utf-8") as f:
            f.write(formatted_message + "\n")