from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.predefined_scaling_metric_type import PredefinedScalingMetricTypeOrStr


class PredefinedScalingMetricSpecification(SdkBaseModel):
    predefined_scaling_metric_type: PredefinedScalingMetricTypeOrStr = Field(alias="PredefinedScalingMetricType")
    """The metric type. The ALBRequestCountPerTarget metric type applies only to Auto Scaling groups, Spot Fleet
    requests, and ECS services."""

    resource_label: Optional[str] = Field(default=UNSET, alias="ResourceLabel")
    """Identifies the resource associated with the metric type. You can't specify a resource label unless the metric
    type is ALBRequestCountPerTarget and there is a target group for an Application Load Balancer attached to the Auto
    Scaling group, Spot Fleet request, or ECS service. You create the resource label by appending the final portion of
    the load balancer ARN and the final portion of the target group ARN into a single value, separated by a forward
    slash (/). The format is app///targetgroup//, where: app// is the final portion of the load balancer ARN
    targetgroup// is the final portion of the t"""


class PredefinedScalingMetricSpecificationDict(TypedDict):
    predefined_scaling_metric_type: PredefinedScalingMetricTypeOrStr
    resource_label: NotRequired[str]
