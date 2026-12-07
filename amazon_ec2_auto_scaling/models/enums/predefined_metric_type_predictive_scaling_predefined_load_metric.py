from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PredefinedMetricTypePredictiveScalingPredefinedLoadMetric(str, Enum):
    """The metric type."""

    ASG_TOTAL_CPU_UTILIZATION = "ASGTotalCPUUtilization"
    ASG_TOTAL_NETWORK_IN = "ASGTotalNetworkIn"
    ASG_TOTAL_NETWORK_OUT = "ASGTotalNetworkOut"
    ALB_TARGET_GROUP_REQUEST_COUNT = "ALBTargetGroupRequestCount"

    __str__ = str.__str__


PredefinedMetricTypePredictiveScalingPredefinedLoadMetricOrStr: TypeAlias = Annotated[
    PredefinedMetricTypePredictiveScalingPredefinedLoadMetric | str,
    open_enum_validator(PredefinedMetricTypePredictiveScalingPredefinedLoadMetric),
]
