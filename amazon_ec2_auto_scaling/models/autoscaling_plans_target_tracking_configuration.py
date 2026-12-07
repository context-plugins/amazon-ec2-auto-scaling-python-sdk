from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customized_scaling_metric_specification import (
    CustomizedScalingMetricSpecification,
    CustomizedScalingMetricSpecificationDict,
)
from .predefined_scaling_metric_specification import (
    PredefinedScalingMetricSpecification,
    PredefinedScalingMetricSpecificationDict,
)


class AutoscalingPlansTargetTrackingConfiguration(SdkBaseModel):
    predefined_scaling_metric_specification: Optional[PredefinedScalingMetricSpecification] = Field(
        default=UNSET, alias="PredefinedScalingMetricSpecification"
    )
    customized_scaling_metric_specification: Optional[CustomizedScalingMetricSpecification] = Field(
        default=UNSET, alias="CustomizedScalingMetricSpecification"
    )
    target_value: float = Field(alias="TargetValue")
    """The target value for the metric. Although this property accepts numbers of type Double, it won't accept values
    that are either too small or too large. Values must be in the range of -2^360 to 2^360."""

    disable_scale_in: Optional[bool] = Field(default=UNSET, alias="DisableScaleIn")
    """Indicates whether scale in by the target tracking scaling policy is disabled. If the value is true, scale in is
    disabled and the target tracking scaling policy doesn't remove capacity from the scalable resource. Otherwise, scale
    in is enabled and the target tracking scaling policy can remove capacity from the scalable resource. The default
    value is false."""

    scale_out_cooldown: Optional[int] = Field(default=UNSET, alias="ScaleOutCooldown")
    """The amount of time, in seconds, to wait for a previous scale-out activity to take effect. This property is not
    used if the scalable resource is an Auto Scaling group. With the scale-out cooldown period, the intention is to
    continuously (but not excessively) scale out. After Auto Scaling successfully scales out using a target tracking
    scaling policy, it starts to calculate the cooldown time. The scaling policy won't increase the desired capacity
    again unless either a larger scale out is triggered or the cooldown period ends."""

    scale_in_cooldown: Optional[int] = Field(default=UNSET, alias="ScaleInCooldown")
    """The amount of time, in seconds, after a scale-in activity completes before another scale-in activity can start.
    This property is not used if the scalable resource is an Auto Scaling group. With the scale-in cooldown period, the
    intention is to scale in conservatively to protect your application’s availability, so scale-in activities are
    blocked until the cooldown period has expired. However, if another alarm triggers a scale-out activity during the
    scale-in cooldown period, Auto Scaling scales out the target immediately. In this case, the scale-in cooldown period
    stops and doesn't complete."""

    estimated_instance_warmup: Optional[int] = Field(default=UNSET, alias="EstimatedInstanceWarmup")
    """The estimated time, in seconds, until a newly launched instance can contribute to the CloudWatch metrics. This
    value is used only if the resource is an Auto Scaling group."""


class AutoscalingPlansTargetTrackingConfigurationDict(TypedDict):
    predefined_scaling_metric_specification: NotRequired[PredefinedScalingMetricSpecificationDict]
    customized_scaling_metric_specification: NotRequired[CustomizedScalingMetricSpecificationDict]
    target_value: float
    disable_scale_in: NotRequired[bool]
    scale_out_cooldown: NotRequired[int]
    scale_in_cooldown: NotRequired[int]
    estimated_instance_warmup: NotRequired[int]
