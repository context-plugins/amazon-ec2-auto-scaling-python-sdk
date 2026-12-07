from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnterStandbyQuery(SdkBaseModel):
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances. You can specify up to 20 instances."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    should_decrement_desired_capacity: bool = Field(alias="ShouldDecrementDesiredCapacity")
    """Indicates whether to decrement the desired capacity of the Auto Scaling group by the number of instances moved to
    Standby mode."""


class EnterStandbyQueryDict(TypedDict):
    instance_ids: NotRequired[list[str]]
    auto_scaling_group_name: str
    should_decrement_desired_capacity: bool
