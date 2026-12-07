from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeScalingPlans(str, Enum):
    ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_DESCRIBE_SCALING_PLANS = "AnyScaleScalingPlannerFrontendService.DescribeScalingPlans"

    __str__ = str.__str__


XAmzTargetDescribeScalingPlansOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeScalingPlans | str, open_enum_validator(XAmzTargetDescribeScalingPlans)
]
