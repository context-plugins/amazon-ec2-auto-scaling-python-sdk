from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PredictiveScalingMode(str, Enum):
    """The predictive scaling mode. The default value is ForecastAndScale. Otherwise, AWS Auto Scaling forecasts
    capacity but does not create any scheduled scaling actions based on the capacity forecast."""

    FORECAST_AND_SCALE = "ForecastAndScale"
    FORECAST_ONLY = "ForecastOnly"

    __str__ = str.__str__


PredictiveScalingModeOrStr: TypeAlias = Annotated[
    PredictiveScalingMode | str, open_enum_validator(PredictiveScalingMode)
]
