from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachInstancesError:
    def map(self, status_code: int, content: bytes) -> DetachInstancesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_instances_error_mapper: Final[ErrorMapper[DetachInstancesErrorBody]] = _DetachInstancesError()
