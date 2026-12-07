from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeLifecycleHooksRequest(SdkBaseModel):
    action: Literal["DescribeLifecycleHooks"] = Field(default="DescribeLifecycleHooks", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    lifecycle_hook_names: Optional[list[str]] = Field(default=UNSET, alias="LifecycleHookNames")
    """The names of one or more lifecycle hooks. If you omit this property, all lifecycle hooks are described."""


class ActionDescribeLifecycleHooksRequestDict(TypedDict):
    action: Literal["DescribeLifecycleHooks"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    lifecycle_hook_names: NotRequired[list[str]]
