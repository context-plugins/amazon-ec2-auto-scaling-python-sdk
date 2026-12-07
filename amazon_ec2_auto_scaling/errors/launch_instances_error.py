from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

LaunchInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _LaunchInstancesError:
    def map(self, status_code: int, content: bytes) -> LaunchInstancesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


launch_instances_error_mapper: Final[ErrorMapper[LaunchInstancesErrorBody]] = _LaunchInstancesError()
