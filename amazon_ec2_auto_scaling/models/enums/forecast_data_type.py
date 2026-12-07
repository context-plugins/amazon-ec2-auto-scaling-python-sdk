from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ForecastDataType(str, Enum):
    """The type of forecast data to get. LoadForecast: The load metric forecast. CapacityForecast: The capacity
    forecast. ScheduledActionMinCapacity: The minimum capacity for each scheduled scaling action. This data is
    calculated as the larger of two values: the capacity forecast or the minimum capacity in the scaling instruction.
    ScheduledActionMaxCapacity: The maximum capacity for each scheduled scaling action. The calculation used is
    determined by the predictive scaling maximum capacity behavior setting in the scaling instruction."""

    CAPACITY_FORECAST = "CapacityForecast"
    LOAD_FORECAST = "LoadForecast"
    SCHEDULED_ACTION_MIN_CAPACITY = "ScheduledActionMinCapacity"
    SCHEDULED_ACTION_MAX_CAPACITY = "ScheduledActionMaxCapacity"

    __str__ = str.__str__


ForecastDataTypeOrStr: TypeAlias = Annotated[ForecastDataType | str, open_enum_validator(ForecastDataType)]
