from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .datapoint import Datapoint, DatapointDict


class GetScalingPlanResourceForecastDataResponse(SdkBaseModel):
    datapoints: list[Datapoint] = Field(alias="Datapoints")
    """The data points to return."""


class GetScalingPlanResourceForecastDataResponseDict(TypedDict):
    datapoints: list[DatapointDict]
