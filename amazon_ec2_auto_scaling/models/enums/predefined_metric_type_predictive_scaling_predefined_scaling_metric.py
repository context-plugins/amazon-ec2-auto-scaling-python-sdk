from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PredefinedMetricTypePredictiveScalingPredefinedScalingMetric(str, Enum):
    """The metric type."""

    ASG_AVERAGE_CPU_UTILIZATION = "ASGAverageCPUUtilization"
    ASG_AVERAGE_NETWORK_IN = "ASGAverageNetworkIn"
    ASG_AVERAGE_NETWORK_OUT = "ASGAverageNetworkOut"
    ALB_REQUEST_COUNT_PER_TARGET = "ALBRequestCountPerTarget"

    __str__ = str.__str__


PredefinedMetricTypePredictiveScalingPredefinedScalingMetricOrStr: TypeAlias = Annotated[
    PredefinedMetricTypePredictiveScalingPredefinedScalingMetric | str,
    open_enum_validator(PredefinedMetricTypePredictiveScalingPredefinedScalingMetric),
]
