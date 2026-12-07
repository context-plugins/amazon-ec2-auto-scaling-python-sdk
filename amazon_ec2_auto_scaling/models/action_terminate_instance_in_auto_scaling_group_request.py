from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionTerminateInstanceInAutoScalingGroupRequest(SdkBaseModel):
    action: Literal["TerminateInstanceInAutoScalingGroup"] = Field(
        default="TerminateInstanceInAutoScalingGroup", alias="Action"
    )
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances. You can specify up to 100 instances. This parameter requires that you also specify
    AutoScalingGroupName."""

    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group. Required when using InstanceIds."""

    should_decrement_desired_capacity: bool = Field(alias="ShouldDecrementDesiredCapacity")
    """Indicates whether terminating the instance also decrements the size of the Auto Scaling group."""


class ActionTerminateInstanceInAutoScalingGroupRequestDict(TypedDict):
    action: Literal["TerminateInstanceInAutoScalingGroup"]
    version: Literal["2011-01-01"]
    instance_id: NotRequired[str]
    instance_ids: NotRequired[list[str]]
    auto_scaling_group_name: NotRequired[str]
    should_decrement_desired_capacity: bool
