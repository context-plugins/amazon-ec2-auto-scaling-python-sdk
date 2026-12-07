from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .predictive_scaling_metric_specification import (
    PredictiveScalingMetricSpecification,
    PredictiveScalingMetricSpecificationDict,
)


class LoadForecast(SdkBaseModel):
    timestamps: list[RFC3339DateTime] = Field(alias="Timestamps")
    """The timestamps for the data points, in UTC format."""

    values: list[float] = Field(alias="Values")
    """The values of the data points."""

    metric_specification: PredictiveScalingMetricSpecification = Field(alias="MetricSpecification")


class LoadForecastDict(TypedDict):
    timestamps: list[RFC3339DateTime]
    values: list[float]
    metric_specification: PredictiveScalingMetricSpecificationDict
