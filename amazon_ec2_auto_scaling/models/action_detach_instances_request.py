from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDetachInstancesRequest(SdkBaseModel):
    action: Literal["DetachInstances"] = Field(default="DetachInstances", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances. You can specify up to 20 instances."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    should_decrement_desired_capacity: bool = Field(alias="ShouldDecrementDesiredCapacity")
    """Indicates whether the Auto Scaling group decrements the desired capacity value by the number of instances
    detached."""


class ActionDetachInstancesRequestDict(TypedDict):
    action: Literal["DetachInstances"]
    version: Literal["2011-01-01"]
    instance_ids: NotRequired[list[str]]
    auto_scaling_group_name: str
    should_decrement_desired_capacity: bool
