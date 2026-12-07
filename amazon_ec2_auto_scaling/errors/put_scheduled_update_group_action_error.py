from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutScheduledUpdateGroupActionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutScheduledUpdateGroupActionError:
    def map(self, status_code: int, content: bytes) -> PutScheduledUpdateGroupActionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_scheduled_update_group_action_error_mapper: Final[
    ErrorMapper[PutScheduledUpdateGroupActionErrorBody]
] = _PutScheduledUpdateGroupActionError()
