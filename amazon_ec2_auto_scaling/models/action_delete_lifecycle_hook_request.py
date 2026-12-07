from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteLifecycleHookRequest(SdkBaseModel):
    action: Literal["DeleteLifecycleHook"] = Field(default="DeleteLifecycleHook", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    lifecycle_hook_name: str = Field(alias="LifecycleHookName")
    """The name of the lifecycle hook."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""


class ActionDeleteLifecycleHookRequestDict(TypedDict):
    action: Literal["DeleteLifecycleHook"]
    version: Literal["2011-01-01"]
    lifecycle_hook_name: str
    auto_scaling_group_name: str
