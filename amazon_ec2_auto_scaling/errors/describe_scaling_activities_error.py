from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeScalingActivitiesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeScalingActivitiesError:
    def map(self, status_code: int, content: bytes) -> DescribeScalingActivitiesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_scaling_activities_error_mapper: Final[
    ErrorMapper[DescribeScalingActivitiesErrorBody]
] = _DescribeScalingActivitiesError()
