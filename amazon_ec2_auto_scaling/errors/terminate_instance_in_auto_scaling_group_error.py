from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TerminateInstanceInAutoScalingGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TerminateInstanceInAutoScalingGroupError:
    def map(self, status_code: int, content: bytes) -> TerminateInstanceInAutoScalingGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


terminate_instance_in_auto_scaling_group_error_mapper: Final[
    ErrorMapper[TerminateInstanceInAutoScalingGroupErrorBody]
] = _TerminateInstanceInAutoScalingGroupError()
