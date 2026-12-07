from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAutoScalingGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAutoScalingGroupError:
    def map(self, status_code: int, content: bytes) -> UpdateAutoScalingGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_auto_scaling_group_error_mapper: Final[
    ErrorMapper[UpdateAutoScalingGroupErrorBody]
] = _UpdateAutoScalingGroupError()
