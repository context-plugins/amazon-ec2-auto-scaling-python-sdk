from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateScalingPlan(str, Enum):
    ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_UPDATE_SCALING_PLAN = "AnyScaleScalingPlannerFrontendService.UpdateScalingPlan"

    __str__ = str.__str__


XAmzTargetUpdateScalingPlanOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateScalingPlan | str, open_enum_validator(XAmzTargetUpdateScalingPlan)
]
