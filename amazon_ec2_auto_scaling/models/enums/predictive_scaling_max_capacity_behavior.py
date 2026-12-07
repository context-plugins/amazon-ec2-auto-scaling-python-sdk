from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PredictiveScalingMaxCapacityBehavior(str, Enum):
    """Defines the behavior that should be applied if the forecast capacity approaches or exceeds the maximum capacity
    specified for the resource. The default value is SetForecastCapacityToMaxCapacity. The following are possible
    values: SetForecastCapacityToMaxCapacity - AWS Auto Scaling cannot scale resource capacity higher than the maximum
    capacity. The maximum capacity is enforced as a hard limit. SetMaxCapacityToForecastCapacity - AWS Auto Scaling may
    scale resource capacity higher than the maximum capacity to equal but not exceed forecast capacity.
    SetMaxCapacityAboveForecastCapacity - AWS Auto"""

    SET_FORECAST_CAPACITY_TO_MAX_CAPACITY = "SetForecastCapacityToMaxCapacity"
    SET_MAX_CAPACITY_TO_FORECAST_CAPACITY = "SetMaxCapacityToForecastCapacity"
    SET_MAX_CAPACITY_ABOVE_FORECAST_CAPACITY = "SetMaxCapacityAboveForecastCapacity"

    __str__ = str.__str__


PredictiveScalingMaxCapacityBehaviorOrStr: TypeAlias = Annotated[
    PredictiveScalingMaxCapacityBehavior | str, open_enum_validator(PredictiveScalingMaxCapacityBehavior)
]
