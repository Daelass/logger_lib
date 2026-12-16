import copy
from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any, Mapping, cast
from .levels import LogLevel

_UNSET: Mapping[str, Any] = cast(Mapping[str, Any], object())

def _freeze_value(value: Any) -> Any:
    if isinstance(value, Mapping):
        return MappingProxyType({k: _freeze_value(v) for k, v in value.items()})
    if isinstance(value, list):
        return tuple(_freeze_value(v) for v in value)
    if isinstance(value, set):
        return(_freeze_value(v) for v in value)
    return copy.deepcopy(value)

@dataclass(frozen=True) # Immutable (değiştirilemez) veri paketi.
class LogRecord:
    level: LogLevel
    message: str
    logger_name: str
    timestamp: datetime = field(default_factory=lambda: datetime.now().astimezone())
    extra: Mapping[str, Any] = field(default=_UNSET)

    def __post_init__(self) -> None:
        if self.extra is _UNSET:
            object.__setattr__(self, "extra", {})
        else:
            frozen_extra = _freeze_value(dict(self.extra)) if self.extra else MappingProxyType({})
            object.__setattr__(self, "extra", frozen_extra)