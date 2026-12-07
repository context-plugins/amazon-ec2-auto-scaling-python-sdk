from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PredefinedMetricTypePredefinedMetricSpecification(str, Enum):
    """The metric type. The following predefined metrics are available: ASGAverageCPUUtilization - Average CPU
    utilization of the Auto Scaling group. ASGAverageNetworkIn - Average number of bytes received on all network
    interfaces by the Auto Scaling group. ASGAverageNetworkOut - Average number of bytes sent out on all network
    interfaces by the Auto Scaling group. ALBRequestCountPerTarget - Average Application Load Balancer request count per
    target for your Auto Scaling group."""

    ASG_AVERAGE_CPU_UTILIZATION = "ASGAverageCPUUtilization"
    ASG_AVERAGE_NETWORK_IN = "ASGAverageNetworkIn"
    ASG_AVERAGE_NETWORK_OUT = "ASGAverageNetworkOut"
    ALB_REQUEST_COUNT_PER_TARGET = "ALBRequestCountPerTarget"

    __str__ = str.__str__


PredefinedMetricTypePredefinedMetricSpecificationOrStr: TypeAlias = Annotated[
    PredefinedMetricTypePredefinedMetricSpecification | str,
    open_enum_validator(PredefinedMetricTypePredefinedMetricSpecification),
]
