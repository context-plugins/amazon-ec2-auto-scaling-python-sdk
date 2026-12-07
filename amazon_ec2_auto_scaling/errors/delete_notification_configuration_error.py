from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteNotificationConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteNotificationConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteNotificationConfigurationErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_notification_configuration_error_mapper: Final[
    ErrorMapper[DeleteNotificationConfigurationErrorBody]
] = _DeleteNotificationConfigurationError()
