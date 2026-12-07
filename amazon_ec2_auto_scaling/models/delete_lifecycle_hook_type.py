from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLifecycleHookType(SdkBaseModel):
    lifecycle_hook_name: str = Field(alias="LifecycleHookName")
    """The name of the lifecycle hook."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""


class DeleteLifecycleHookTypeDict(TypedDict):
    lifecycle_hook_name: str
    auto_scaling_group_name: str
