from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RecordLifecycleActionHeartbeatErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RecordLifecycleActionHeartbeatError:
    def map(self, status_code: int, content: bytes) -> RecordLifecycleActionHeartbeatErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


record_lifecycle_action_heartbeat_error_mapper: Final[
    ErrorMapper[RecordLifecycleActionHeartbeatErrorBody]
] = _RecordLifecycleActionHeartbeatError()
