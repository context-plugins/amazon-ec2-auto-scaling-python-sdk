from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric import Metric, MetricDict


class TargetTrackingMetricStat(SdkBaseModel):
    metric: Metric = Field(alias="Metric")
    stat: str = Field(alias="Stat")
    """The statistic to return. It can include any CloudWatch statistic or extended statistic. For a list of valid
    values, see the table in Statistics in the Amazon CloudWatch User Guide. The most commonly used metric for scaling
    is Average."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The unit to use for the returned data points. For a complete list of the units that CloudWatch supports, see the
    MetricDatum data type in the Amazon CloudWatch API Reference."""

    period: Optional[int] = Field(default=UNSET, alias="Period")
    """The period of the metric in seconds. The default value is 60. Accepted values are 10, 30, and 60. For high
    resolution metric, set the value to less than 60. For more information, see Create a target tracking policy using
    high-resolution metrics for faster response."""


class TargetTrackingMetricStatDict(TypedDict):
    metric: MetricDict
    stat: str
    unit: NotRequired[str]
    period: NotRequired[int]
