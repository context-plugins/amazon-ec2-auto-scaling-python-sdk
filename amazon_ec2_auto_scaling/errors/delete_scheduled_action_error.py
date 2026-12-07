from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteScheduledActionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteScheduledActionError:
    def map(self, status_code: int, content: bytes) -> DeleteScheduledActionErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_scheduled_action_error_mapper: Final[ErrorMapper[DeleteScheduledActionErrorBody]] = _DeleteScheduledActionError()
