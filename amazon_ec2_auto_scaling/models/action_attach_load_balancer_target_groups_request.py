from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionAttachLoadBalancerTargetGroupsRequest(SdkBaseModel):
    action: Literal["AttachLoadBalancerTargetGroups"] = Field(default="AttachLoadBalancerTargetGroups", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    target_group_arns: list[str] = Field(alias="TargetGroupARNs")
    """The Amazon Resource Names (ARNs) of the target groups. You can specify up to 10 target groups. To get the ARN of
    a target group, use the Elastic Load Balancing DescribeTargetGroups API operation."""


class ActionAttachLoadBalancerTargetGroupsRequestDict(TypedDict):
    action: Literal["AttachLoadBalancerTargetGroups"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    target_group_arns: list[str]
