from abc import ABC, abstractmethod
import os
import sys
import threading
from typing import Any
from .levels import LogLevel
from .record import LogRecord
from .formatters import BaseFormatter, TextFormatter

_REGISTRY_LOCK = threading.Lock()
_STREAM_LOCKS: dict[Any, threading.RLock] = {}

def _get_stream_lock(key: Any) -> threading.RLock:
    with _REGISTRY_LOCK:
        lock = _STREAM_LOCKS.get(key)
        if lock is None:
            lock = threading.RLock()
            _STREAM_LOCKS[key] = lock
        return lock

class BaseHandler(ABC):
    def __init__(self, level: LogLevel = LogLevel.DEBUG, formatter: BaseFormatter | None = None):
        self.level = level
        self.formatter = formatter if formatter is not None else TextFormatter()
        self._lock = threading.RLock()
        self._local = threading.local() # Thread güvenliği için

    def _get_target_lock(self) -> threading.RLock:
        return self._lock

    def handle(self, record: LogRecord) -> None:
        if record.level < self.level:
            return
        if getattr(self._local, "emitting", False):
            return
        self._local.emitting = True
        try:
            with self._lock:
                formatted_msg = self.formatter.format(record)
                target_lock = self._get_target_lock()
                with target_lock:
                    self.emit(formatted_msg)
        finally:
            self._local.emitting = False

    @abstractmethod
    def emit(self, formatted_message: str) -> None:
        """Biçimlendirilmiş mesajı fiziksel hedefe yazar."""
        pass

class ConsoleHandler(BaseHandler):
    def __init__(self, level: LogLevel = LogLevel.DEBUG, formatter: BaseFormatter | None = None, stream: Any = None):
        super().__init__(level, formatter)
        self.stream = stream

    def _active_stream(self) -> Any:
        return self.stream if self.stream is not None else sys.stdout

    def _get_target_lock(self) -> threading.RLock:
        return _get_stream_lock(id(self._active_stream()))

    def emit(self, formatted_message: str) -> None:
        out = self._active_stream()
        out.write(formatted_message + "\n")
        out.flush()

class FileHandler(BaseHandler):
    def __init__(self, filepath: str, level: LogLevel = LogLevel.DEBUG, formatter: BaseFormatter | None = None):
        super().__init__(level, formatter)
        self.filepath = filepath
        self._abs_path = os.path.abspath(filepath)

    def _get_target_lock(self) -> threading.RLock:
        return _get_stream_lock(self._abs_path)

    def emit(self, formatted_message: str) -> None:
        with open(self.filepath, mode="a", encoding="utf-8") as f:
            f.write(formatted_message + "\n")