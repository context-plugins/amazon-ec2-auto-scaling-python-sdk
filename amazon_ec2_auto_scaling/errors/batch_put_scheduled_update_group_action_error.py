from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchPutScheduledUpdateGroupActionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchPutScheduledUpdateGroupActionError:
    def map(self, status_code: int, content: bytes) -> BatchPutScheduledUpdateGroupActionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_put_scheduled_update_group_action_error_mapper: Final[
    ErrorMapper[BatchPutScheduledUpdateGroupActionErrorBody]
] = _BatchPutScheduledUpdateGroupActionError()
