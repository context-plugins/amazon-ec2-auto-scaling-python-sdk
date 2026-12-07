from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .predictive_scaling_configuration import PredictiveScalingConfiguration, PredictiveScalingConfigurationDict
from .step_adjustment import StepAdjustment, StepAdjustmentDict
from .target_tracking_configuration import TargetTrackingConfiguration, TargetTrackingConfigurationDict


class ActionPutScalingPolicyRequest(SdkBaseModel):
    action: Literal["PutScalingPolicy"] = Field(default="PutScalingPolicy", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy."""

    policy_type: Optional[str] = Field(default=UNSET, alias="PolicyType")
    """One of the following policy types: TargetTrackingScaling StepScaling SimpleScaling (default) PredictiveScaling"""

    adjustment_type: Optional[str] = Field(default=UNSET, alias="AdjustmentType")
    """Specifies how the scaling adjustment is interpreted (for example, an absolute number or a percentage). The valid
    values are ChangeInCapacity, ExactCapacity, and PercentChangeInCapacity. Required if the policy type is StepScaling
    or SimpleScaling. For more information, see Scaling adjustment types in the Amazon EC2 Auto Scaling User Guide."""

    min_adjustment_step: Optional[int] = Field(default=UNSET, alias="MinAdjustmentStep")
    """Available for backward compatibility. Use MinAdjustmentMagnitude instead."""

    min_adjustment_magnitude: Optional[int] = Field(default=UNSET, alias="MinAdjustmentMagnitude")
    """The minimum value to scale by when the adjustment type is PercentChangeInCapacity. For example, suppose that you
    create a step scaling policy to scale out an Auto Scaling group by 25 percent and you specify a
    MinAdjustmentMagnitude of 2. If the group has 4 instances and the scaling policy is performed, 25 percent of 4 is 1.
    However, because you specified a MinAdjustmentMagnitude of 2, Amazon EC2 Auto Scaling scales out the group by 2
    instances. Valid only if the policy type is StepScaling or SimpleScaling. For more information, see Scaling
    adjustment types in the Amazon EC2 Auto Scaling User G"""

    scaling_adjustment: Optional[int] = Field(default=UNSET, alias="ScalingAdjustment")
    """The amount by which to scale, based on the specified adjustment type. A positive value adds to the current
    capacity while a negative number removes from the current capacity. For exact capacity, you must specify a
    non-negative value. Required if the policy type is SimpleScaling. (Not used with any other policy type.)"""

    cooldown: Optional[int] = Field(default=UNSET, alias="Cooldown")
    """A cooldown period, in seconds, that applies to a specific simple scaling policy. When a cooldown period is
    specified here, it overrides the default cooldown. Valid only if the policy type is SimpleScaling. For more
    information, see Scaling cooldowns for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. Default:
    None"""

    metric_aggregation_type: Optional[str] = Field(default=UNSET, alias="MetricAggregationType")
    """The aggregation type for the CloudWatch metrics. The valid values are Minimum, Maximum, and Average. If the
    aggregation type is null, the value is treated as Average. Valid only if the policy type is StepScaling."""

    step_adjustments: Optional[list[StepAdjustment]] = Field(default=UNSET, alias="StepAdjustments")
    """A set of adjustments that enable you to scale based on the size of the alarm breach. Required if the policy type
    is StepScaling. (Not used with any other policy type.)"""

    estimated_instance_warmup: Optional[int] = Field(default=UNSET, alias="EstimatedInstanceWarmup")
    """Not needed if the default instance warmup is defined for the group. The estimated time, in seconds, until a newly
    launched instance can contribute to the CloudWatch metrics. This warm-up period applies to instances launched due to
    a specific target tracking or step scaling policy. When a warm-up period is specified here, it overrides the default
    instance warmup. Valid only if the policy type is TargetTrackingScaling or StepScaling. The default is to use the
    value for the default instance warmup defined for the group. If default instance warmup is null, then
    EstimatedInstanceWarmup falls back t"""

    target_tracking_configuration: Optional[TargetTrackingConfiguration] = Field(
        default=UNSET, alias="TargetTrackingConfiguration"
    )
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether the scaling policy is enabled or disabled. The default is enabled. For more information, see
    Disable a scaling policy for an Auto Scaling group in the Amazon EC2 Auto Scaling User Guide."""

    predictive_scaling_configuration: Optional[PredictiveScalingConfiguration] = Field(
        default=UNSET, alias="PredictiveScalingConfiguration"
    )


class ActionPutScalingPolicyRequestDict(TypedDict):
    action: Literal["PutScalingPolicy"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    policy_name: str
    policy_type: NotRequired[str]
    adjustment_type: NotRequired[str]
    min_adjustment_step: NotRequired[int]
    min_adjustment_magnitude: NotRequired[int]
    scaling_adjustment: NotRequired[int]
    cooldown: NotRequired[int]
    metric_aggregation_type: NotRequired[str]
    step_adjustments: NotRequired[list[StepAdjustmentDict]]
    estimated_instance_warmup: NotRequired[int]
    target_tracking_configuration: NotRequired[TargetTrackingConfigurationDict]
    enabled: NotRequired[bool]
    predictive_scaling_configuration: NotRequired[PredictiveScalingConfigurationDict]
