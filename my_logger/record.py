from dataclasses import dataclass, field
from datetime import datetime, timezone
from my_logger.levels import LogLevel

@dataclass(frozen=True) # Immutable (değiştirilemez) veri paketi.
class LogRecord:
    level: LogLevel
    message: str
    logger_name: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    extra: dict = field(default_factory=dict)