from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteScalingPlan(str, Enum):
    ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_DELETE_SCALING_PLAN = "AnyScaleScalingPlannerFrontendService.DeleteScalingPlan"

    __str__ = str.__str__


XAmzTargetDeleteScalingPlanOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteScalingPlan | str, open_enum_validator(XAmzTargetDeleteScalingPlan)
]
