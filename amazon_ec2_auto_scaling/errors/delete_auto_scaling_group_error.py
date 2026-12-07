from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAutoScalingGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAutoScalingGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteAutoScalingGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_auto_scaling_group_error_mapper: Final[
    ErrorMapper[DeleteAutoScalingGroupErrorBody]
] = _DeleteAutoScalingGroupError()
