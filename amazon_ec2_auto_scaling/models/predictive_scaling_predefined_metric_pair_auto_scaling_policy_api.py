from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.predefined_metric_type_predictive_scaling_predefined_metric_pair import (
    PredefinedMetricTypePredictiveScalingPredefinedMetricPairOrStr,
)


class PredictiveScalingPredefinedMetricPairAutoScalingPolicyApi(SdkBaseModel):
    predefined_metric_type: PredefinedMetricTypePredictiveScalingPredefinedMetricPairOrStr = Field(
        alias="PredefinedMetricType"
    )
    """Indicates which metrics to use. There are two different types of metrics for each metric type: one is a load
    metric and one is a scaling metric. For example, if the metric type is ASGCPUUtilization, the Auto Scaling group's
    total CPU metric is used as the load metric, and the average CPU metric is used for the scaling metric."""

    resource_label: Optional[str] = Field(default=UNSET, alias="ResourceLabel")
    """A label that uniquely identifies a specific Application Load Balancer target group from which to determine the
    total and average request count served by your Auto Scaling group. You can't specify a resource label unless the
    target group is attached to the Auto Scaling group. You create the resource label by appending the final portion of
    the load balancer ARN and the final portion of the target group ARN into a single value, separated by a forward
    slash (/). The format of the resource label is:
    app/my-alb/778d41231b141a0f/targetgroup/my-alb-target-group/943f017f100becff. Where: app// is the fi"""


class PredictiveScalingPredefinedMetricPairAutoScalingPolicyApiDict(TypedDict):
    predefined_metric_type: PredefinedMetricTypePredictiveScalingPredefinedMetricPairOrStr
    resource_label: NotRequired[str]
