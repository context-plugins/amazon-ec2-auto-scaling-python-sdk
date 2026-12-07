from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAutoScalingScalingPlanApi(str, Enum):
    ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_CREATE_SCALING_PLAN = "AnyScaleScalingPlannerFrontendService.CreateScalingPlan"

    __str__ = str.__str__


XAmzTargetAutoScalingScalingPlanApiOrStr: TypeAlias = Annotated[
    XAmzTargetAutoScalingScalingPlanApi | str, open_enum_validator(XAmzTargetAutoScalingScalingPlanApi)
]
