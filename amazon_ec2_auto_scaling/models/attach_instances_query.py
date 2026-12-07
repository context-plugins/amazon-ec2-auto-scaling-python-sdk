from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachInstancesQuery(SdkBaseModel):
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances. You can specify up to 20 instances."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""


class AttachInstancesQueryDict(TypedDict):
    instance_ids: NotRequired[list[str]]
    auto_scaling_group_name: str
