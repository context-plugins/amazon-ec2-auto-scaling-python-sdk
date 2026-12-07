from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.statistic import StatisticOrStr
from .metric_dimension import MetricDimension, MetricDimensionDict


class CustomizedScalingMetricSpecification(SdkBaseModel):
    metric_name: str = Field(alias="MetricName")
    """The name of the metric."""

    namespace: str = Field(alias="Namespace")
    """The namespace of the metric."""

    dimensions: Optional[list[MetricDimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions of the metric. Conditional: If you published your metric with dimensions, you must specify the
    same dimensions in your customized scaling metric specification."""

    statistic: StatisticOrStr = Field(alias="Statistic")
    """The statistic of the metric."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The unit of the metric."""


class CustomizedScalingMetricSpecificationDict(TypedDict):
    metric_name: str
    namespace: str
    dimensions: NotRequired[list[MetricDimensionDict]]
    statistic: StatisticOrStr
    unit: NotRequired[str]
