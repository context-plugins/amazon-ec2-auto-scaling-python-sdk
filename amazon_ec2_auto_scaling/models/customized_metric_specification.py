from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.statistic import StatisticOrStr
from .metric_dimension import MetricDimension, MetricDimensionDict
from .target_tracking_metric_data_query import TargetTrackingMetricDataQuery, TargetTrackingMetricDataQueryDict


class CustomizedMetricSpecification(SdkBaseModel):
    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the metric. To get the exact metric name, namespace, and dimensions, inspect the Metric object that
    is returned by a call to ListMetrics."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace of the metric."""

    dimensions: Optional[list[MetricDimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions of the metric. Conditional: If you published your metric with dimensions, you must specify the
    same dimensions in your scaling policy."""

    statistic: Optional[StatisticOrStr] = Field(default=UNSET, alias="Statistic")
    """The statistic of the metric."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The unit of the metric. For a complete list of the units that CloudWatch supports, see the MetricDatum data type
    in the Amazon CloudWatch API Reference."""

    period: Optional[int] = Field(default=UNSET, alias="Period")
    """The period of the metric in seconds. The default value is 60. Accepted values are 10, 30, and 60. For high
    resolution metric, set the value to less than 60. For more information, see Create a target tracking policy using
    high-resolution metrics for faster response."""

    metrics: Optional[list[TargetTrackingMetricDataQuery]] = Field(default=UNSET, alias="Metrics")
    """The metrics to include in the target tracking scaling policy, as a metric data query. This can include both raw
    metric and metric math expressions."""


class CustomizedMetricSpecificationDict(TypedDict):
    metric_name: NotRequired[str]
    namespace: NotRequired[str]
    dimensions: NotRequired[list[MetricDimensionDict]]
    statistic: NotRequired[StatisticOrStr]
    unit: NotRequired[str]
    period: NotRequired[int]
    metrics: NotRequired[list[TargetTrackingMetricDataQueryDict]]
