from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetScalingPlanResourceForecastData(str, Enum):
    ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_GET_SCALING_PLAN_RESOURCE_FORECAST_DATA = "AnyScaleScalingPlannerFrontendService.GetScalingPlanResourceForecastData"

    __str__ = str.__str__


XAmzTargetGetScalingPlanResourceForecastDataOrStr: TypeAlias = Annotated[
    XAmzTargetGetScalingPlanResourceForecastData | str,
    open_enum_validator(XAmzTargetGetScalingPlanResourceForecastData),
]
