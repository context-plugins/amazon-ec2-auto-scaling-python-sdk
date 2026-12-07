from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric import Metric, MetricDict


class MetricStat(SdkBaseModel):
    metric: Metric = Field(alias="Metric")
    stat: str = Field(alias="Stat")
    """The statistic to return. It can include any CloudWatch statistic or extended statistic. For a list of valid
    values, see the table in Statistics in the Amazon CloudWatch User Guide. The most commonly used metrics for
    predictive scaling are Average and Sum."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The unit to use for the returned data points. For a complete list of the units that CloudWatch supports, see the
    MetricDatum data type in the Amazon CloudWatch API Reference."""


class MetricStatDict(TypedDict):
    metric: MetricDict
    stat: str
    unit: NotRequired[str]
