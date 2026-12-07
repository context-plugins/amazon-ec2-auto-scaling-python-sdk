from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLifecycleHooksType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    lifecycle_hook_names: Optional[list[str]] = Field(default=UNSET, alias="LifecycleHookNames")
    """The names of one or more lifecycle hooks. If you omit this property, all lifecycle hooks are described."""


class DescribeLifecycleHooksTypeDict(TypedDict):
    auto_scaling_group_name: str
    lifecycle_hook_names: NotRequired[list[str]]
