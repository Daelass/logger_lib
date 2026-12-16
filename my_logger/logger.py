import sys
import threading
from .levels import LogLevel
from .record import LogRecord
from .handlers import BaseHandler

class Logger:
    def __init__(self, name: str, level: LogLevel = LogLevel.DEBUG):
        self.name = name
        self.level = level
        self._handlers: list[BaseHandler] = []
        self._lock = threading.RLock()

    def add_handler(self, handler: BaseHandler) -> None:
        with self._lock:
            if handler not in self._handlers:
                self._handlers.append(handler)

    def remove_handler(self, handler: BaseHandler) -> None:
        with self._lock:
            if handler in self._handlers:
                self._handlers.remove(handler)

    def _report_internal_error(self, err: Exception) -> None:
        msg = f"[Logger Internal Error]: {err}\n"
        try:
            if sys.stdout is not None:
                sys.stdout.write(msg)
                sys.stdout.flush()
                return
        except Exception:
            pass
        try:
            if sys.stderr is not None:
                sys.stderr.write(msg)
                sys.stderr.flush()
        except Exception:
            pass

    def _log(self, level: LogLevel, message: str, /, **extra) -> None:
        if level < self.level:
            return

        record = LogRecord(
            level=level,
            message=message,
            logger_name=self.name,
            extra=extra,
        )

        with self._lock:
            handlers_snapshot = list(self._handlers)
        for handler in handlers_snapshot:
            try:
                handler.handle(record)
            except Exception as e:
                self._report_internal_error(e)

    def debug(self, msg: str, /, **extra) -> None:
        self._log(LogLevel.DEBUG, msg, **extra)

    def info(self, msg: str, /, **extra) -> None:
        self._log(LogLevel.INFO, msg, **extra)

    def warning(self, msg: str, /, **extra) -> None:
        self._log(LogLevel.WARNING, msg, **extra)

    def error(self, msg: str, /, **extra) -> None:
        self._log(LogLevel.ERROR, msg, **extra)

    def critical(self, msg: str, /, **extra) -> None:
        self._log(LogLevel.CRITICAL, msg, **extra)