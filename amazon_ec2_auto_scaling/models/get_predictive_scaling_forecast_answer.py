from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .capacity_forecast import CapacityForecast, CapacityForecastDict
from .load_forecast import LoadForecast, LoadForecastDict


class GetPredictiveScalingForecastAnswer(SdkBaseModel):
    load_forecast: list[LoadForecast] = Field(alias="LoadForecast")
    """The load forecast."""

    capacity_forecast: CapacityForecast = Field(alias="CapacityForecast")
    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The time the forecast was made."""


class GetPredictiveScalingForecastAnswerDict(TypedDict):
    load_forecast: list[LoadForecastDict]
    capacity_forecast: CapacityForecastDict
    update_time: RFC3339DateTime
