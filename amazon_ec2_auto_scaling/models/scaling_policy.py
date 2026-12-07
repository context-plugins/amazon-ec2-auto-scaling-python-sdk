from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm import Alarm, AlarmDict
from .predictive_scaling_configuration import PredictiveScalingConfiguration, PredictiveScalingConfigurationDict
from .step_adjustment import StepAdjustment, StepAdjustmentDict
from .target_tracking_configuration import TargetTrackingConfiguration, TargetTrackingConfigurationDict


class ScalingPolicy(SdkBaseModel):
    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The name of the scaling policy."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="PolicyARN")
    """The Amazon Resource Name (ARN) of the policy."""

    policy_type: Optional[str] = Field(default=UNSET, alias="PolicyType")
    """One of the following policy types: TargetTrackingScaling StepScaling SimpleScaling (default) PredictiveScaling
    For more information, see Target tracking scaling policies and Step and simple scaling policies in the Amazon EC2
    Auto Scaling User Guide."""

    adjustment_type: Optional[str] = Field(default=UNSET, alias="AdjustmentType")
    """Specifies how the scaling adjustment is interpreted (for example, an absolute number or a percentage). The valid
    values are ChangeInCapacity, ExactCapacity, and PercentChangeInCapacity."""

    min_adjustment_step: Optional[int] = Field(default=UNSET, alias="MinAdjustmentStep")
    """Available for backward compatibility. Use MinAdjustmentMagnitude instead."""

    min_adjustment_magnitude: Optional[int] = Field(default=UNSET, alias="MinAdjustmentMagnitude")
    """The minimum value to scale by when the adjustment type is PercentChangeInCapacity."""

    scaling_adjustment: Optional[int] = Field(default=UNSET, alias="ScalingAdjustment")
    """The amount by which to scale, based on the specified adjustment type. A positive value adds to the current
    capacity while a negative number removes from the current capacity."""

    cooldown: Optional[int] = Field(default=UNSET, alias="Cooldown")
    """The duration of the policy's cooldown period, in seconds."""

    step_adjustments: Optional[list[StepAdjustment]] = Field(default=UNSET, alias="StepAdjustments")
    """A set of adjustments that enable you to scale based on the size of the alarm breach."""

    metric_aggregation_type: Optional[str] = Field(default=UNSET, alias="MetricAggregationType")
    """The aggregation type for the CloudWatch metrics. The valid values are Minimum, Maximum, and Average."""

    estimated_instance_warmup: Optional[int] = Field(default=UNSET, alias="EstimatedInstanceWarmup")
    """The estimated time, in seconds, until a newly launched instance can contribute to the CloudWatch metrics."""

    alarms: Optional[list[Alarm]] = Field(default=UNSET, alias="Alarms")
    """The CloudWatch alarms related to the policy."""

    target_tracking_configuration: Optional[TargetTrackingConfiguration] = Field(
        default=UNSET, alias="TargetTrackingConfiguration"
    )
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether the policy is enabled (true) or disabled (false)."""

    predictive_scaling_configuration: Optional[PredictiveScalingConfiguration] = Field(
        default=UNSET, alias="PredictiveScalingConfiguration"
    )


class ScalingPolicyDict(TypedDict):
    auto_scaling_group_name: NotRequired[str]
    policy_name: NotRequired[str]
    policy_arn: NotRequired[str]
    policy_type: NotRequired[str]
    adjustment_type: NotRequired[str]
    min_adjustment_step: NotRequired[int]
    min_adjustment_magnitude: NotRequired[int]
    scaling_adjustment: NotRequired[int]
    cooldown: NotRequired[int]
    step_adjustments: NotRequired[list[StepAdjustmentDict]]
    metric_aggregation_type: NotRequired[str]
    estimated_instance_warmup: NotRequired[int]
    alarms: NotRequired[list[AlarmDict]]
    target_tracking_configuration: NotRequired[TargetTrackingConfigurationDict]
    enabled: NotRequired[bool]
    predictive_scaling_configuration: NotRequired[PredictiveScalingConfigurationDict]
