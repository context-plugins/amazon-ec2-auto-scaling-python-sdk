from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompleteLifecycleActionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompleteLifecycleActionError:
    def map(self, status_code: int, content: bytes) -> CompleteLifecycleActionErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


complete_lifecycle_action_error_mapper: Final[
    ErrorMapper[CompleteLifecycleActionErrorBody]
] = _CompleteLifecycleActionError()
