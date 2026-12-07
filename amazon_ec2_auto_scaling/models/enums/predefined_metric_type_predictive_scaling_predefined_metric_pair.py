from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PredefinedMetricTypePredictiveScalingPredefinedMetricPair(str, Enum):
    """Indicates which metrics to use. There are two different types of metrics for each metric type: one is a load
    metric and one is a scaling metric. For example, if the metric type is ASGCPUUtilization, the Auto Scaling group's
    total CPU metric is used as the load metric, and the average CPU metric is used for the scaling metric."""

    ASGCPU_UTILIZATION = "ASGCPUUtilization"
    ASG_NETWORK_IN = "ASGNetworkIn"
    ASG_NETWORK_OUT = "ASGNetworkOut"
    ALB_REQUEST_COUNT = "ALBRequestCount"

    __str__ = str.__str__


PredefinedMetricTypePredictiveScalingPredefinedMetricPairOrStr: TypeAlias = Annotated[
    PredefinedMetricTypePredictiveScalingPredefinedMetricPair | str,
    open_enum_validator(PredefinedMetricTypePredictiveScalingPredefinedMetricPair),
]
