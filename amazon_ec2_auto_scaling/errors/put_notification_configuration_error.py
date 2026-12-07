from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutNotificationConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutNotificationConfigurationError:
    def map(self, status_code: int, content: bytes) -> PutNotificationConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_notification_configuration_error_mapper: Final[
    ErrorMapper[PutNotificationConfigurationErrorBody]
] = _PutNotificationConfigurationError()
