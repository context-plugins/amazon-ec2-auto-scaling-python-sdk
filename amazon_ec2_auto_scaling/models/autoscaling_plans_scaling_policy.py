from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .autoscaling_plans_target_tracking_configuration import (
    AutoscalingPlansTargetTrackingConfiguration,
    AutoscalingPlansTargetTrackingConfigurationDict,
)


class AutoscalingPlansScalingPolicy(SdkBaseModel):
    policy_name: str = Field(alias="PolicyName")
    """The name of the scaling policy."""

    policy_type: Literal["TargetTrackingScaling"] = Field(default="TargetTrackingScaling", alias="PolicyType")
    """The type of scaling policy."""

    target_tracking_configuration: Optional[AutoscalingPlansTargetTrackingConfiguration] = Field(
        default=UNSET, alias="TargetTrackingConfiguration"
    )


class AutoscalingPlansScalingPolicyDict(TypedDict):
    policy_name: str
    policy_type: Literal["TargetTrackingScaling"]
    target_tracking_configuration: NotRequired[AutoscalingPlansTargetTrackingConfigurationDict]
