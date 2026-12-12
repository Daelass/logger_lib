from .levels import LogLevel
from .record import LogRecord
from .handlers import BaseHandler

class Logger:
    def __init__(self, name: str, level: LogLevel = LogLevel.DEBUG):
        self.name = name
        self.level = level
        self._handlers: list[BaseHandler] = []

    def add_handler(self, handler: BaseHandler) -> None:
        self._handlers.append(handler)

    def _log(self, level: LogLevel, message: str, **extra) -> None:
        if level < self.level:
            return

        record = LogRecord(
            level=level,
            message=message,
            logger_name=self.name,
            extra=extra
        )

        for handler in self._handlers:
            try:
                handler.handle(record)
            except Exception as e:
                # Fail-Safe: Log hatası ana uygulamaya etki etmemeli.
                print(f"[Logger Internal Error]: {e}")

    def debug(self, msg: str, **extra) -> None:
        self._log(LogLevel.DEBUG, msg, **extra)

    def info(self, msg: str, **extra) -> None:
        self._log(LogLevel.INFO, msg, **extra)

    def warning(self, msg: str, **extra) -> None:
        self._log(LogLevel.WARNING, msg, **extra)

    def error(self, msg: str, **extra) -> None:
        self._log(LogLevel.ERROR, msg, **extra)

    def critical(self, msg: str, **extra) -> None:
        self._log(LogLevel.CRITICAL, msg, **extra)