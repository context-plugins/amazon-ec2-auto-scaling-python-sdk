from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchDeleteScheduledActionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchDeleteScheduledActionError:
    def map(self, status_code: int, content: bytes) -> BatchDeleteScheduledActionErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_delete_scheduled_action_error_mapper: Final[
    ErrorMapper[BatchDeleteScheduledActionErrorBody]
] = _BatchDeleteScheduledActionError()
