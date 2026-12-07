from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeScalingPlanResourcesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeScalingPlanResourcesError:
    def map(self, status_code: int, content: bytes) -> DescribeScalingPlanResourcesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_scaling_plan_resources_error_mapper: Final[
    ErrorMapper[DescribeScalingPlanResourcesErrorBody]
] = _DescribeScalingPlanResourcesError()
