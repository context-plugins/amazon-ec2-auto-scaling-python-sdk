from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAttachInstancesRequest(SdkBaseModel):
    action: Literal["AttachInstances"] = Field(default="AttachInstances", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances. You can specify up to 20 instances."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""


class ActionAttachInstancesRequestDict(TypedDict):
    action: Literal["AttachInstances"]
    version: Literal["2011-01-01"]
    instance_ids: NotRequired[list[str]]
    auto_scaling_group_name: str
