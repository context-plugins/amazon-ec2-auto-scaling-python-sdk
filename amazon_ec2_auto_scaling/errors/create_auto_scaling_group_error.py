from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAutoScalingGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAutoScalingGroupError:
    def map(self, status_code: int, content: bytes) -> CreateAutoScalingGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_auto_scaling_group_error_mapper: Final[
    ErrorMapper[CreateAutoScalingGroupErrorBody]
] = _CreateAutoScalingGroupError()
