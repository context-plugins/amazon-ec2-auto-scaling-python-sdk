from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SetDesiredCapacityType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    desired_capacity: int = Field(alias="DesiredCapacity")
    """The desired capacity is the initial capacity of the Auto Scaling group after this operation completes and the
    capacity it attempts to maintain."""

    honor_cooldown: Optional[bool] = Field(default=UNSET, alias="HonorCooldown")
    """Indicates whether Amazon EC2 Auto Scaling waits for the cooldown period to complete before initiating a scaling
    activity to set your Auto Scaling group to its new capacity. By default, Amazon EC2 Auto Scaling does not honor the
    cooldown period during manual scaling activities."""


class SetDesiredCapacityTypeDict(TypedDict):
    auto_scaling_group_name: str
    desired_capacity: int
    honor_cooldown: NotRequired[bool]
