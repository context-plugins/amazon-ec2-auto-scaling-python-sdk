from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteAutoScalingGroupRequest(SdkBaseModel):
    action: Literal["DeleteAutoScalingGroup"] = Field(default="DeleteAutoScalingGroup", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    force_delete: Optional[bool] = Field(default=UNSET, alias="ForceDelete")
    """Specifies that the group is to be deleted along with all instances associated with the group, without waiting for
    all instances to be terminated. This action also deletes any outstanding lifecycle actions associated with the
    group."""


class ActionDeleteAutoScalingGroupRequestDict(TypedDict):
    action: Literal["DeleteAutoScalingGroup"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    force_delete: NotRequired[bool]
