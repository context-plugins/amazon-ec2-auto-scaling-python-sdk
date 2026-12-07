from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetachLoadBalancerTargetGroupsType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    target_group_arns: list[str] = Field(alias="TargetGroupARNs")
    """The Amazon Resource Names (ARN) of the target groups. You can specify up to 10 target groups."""


class DetachLoadBalancerTargetGroupsTypeDict(TypedDict):
    auto_scaling_group_name: str
    target_group_arns: list[str]
