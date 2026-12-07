from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttachLoadBalancerTargetGroupsType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    target_group_arns: list[str] = Field(alias="TargetGroupARNs")
    """The Amazon Resource Names (ARNs) of the target groups. You can specify up to 10 target groups. To get the ARN of
    a target group, use the Elastic Load Balancing DescribeTargetGroups API operation."""


class AttachLoadBalancerTargetGroupsTypeDict(TypedDict):
    auto_scaling_group_name: str
    target_group_arns: list[str]
