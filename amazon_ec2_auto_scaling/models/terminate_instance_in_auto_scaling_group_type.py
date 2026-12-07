from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TerminateInstanceInAutoScalingGroupType(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances. You can specify up to 100 instances. This parameter requires that you also specify
    AutoScalingGroupName."""

    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group. Required when using InstanceIds."""

    should_decrement_desired_capacity: bool = Field(alias="ShouldDecrementDesiredCapacity")
    """Indicates whether terminating the instance also decrements the size of the Auto Scaling group."""


class TerminateInstanceInAutoScalingGroupTypeDict(TypedDict):
    instance_id: NotRequired[str]
    instance_ids: NotRequired[list[str]]
    auto_scaling_group_name: NotRequired[str]
    should_decrement_desired_capacity: bool
