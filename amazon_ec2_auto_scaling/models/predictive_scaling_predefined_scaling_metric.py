from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.predefined_metric_type_predictive_scaling_predefined_scaling_metric import (
    PredefinedMetricTypePredictiveScalingPredefinedScalingMetricOrStr,
)


class PredictiveScalingPredefinedScalingMetric(SdkBaseModel):
    predefined_metric_type: PredefinedMetricTypePredictiveScalingPredefinedScalingMetricOrStr = Field(
        alias="PredefinedMetricType"
    )
    """The metric type."""

    resource_label: Optional[str] = Field(default=UNSET, alias="ResourceLabel")
    """A label that uniquely identifies a specific Application Load Balancer target group from which to determine the
    average request count served by your Auto Scaling group. You can't specify a resource label unless the target group
    is attached to the Auto Scaling group. You create the resource label by appending the final portion of the load
    balancer ARN and the final portion of the target group ARN into a single value, separated by a forward slash (/).
    The format of the resource label is: app/my-alb/778d41231b141a0f/targetgroup/my-alb-target-group/943f017f100becff.
    Where: app// is the final portio"""


class PredictiveScalingPredefinedScalingMetricDict(TypedDict):
    predefined_metric_type: PredefinedMetricTypePredictiveScalingPredefinedScalingMetricOrStr
    resource_label: NotRequired[str]
