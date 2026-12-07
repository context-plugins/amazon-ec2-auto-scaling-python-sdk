from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeLoadBalancerTargetGroupsRequest(SdkBaseModel):
    action: Literal["DescribeLoadBalancerTargetGroups"] = Field(
        default="DescribeLoadBalancerTargetGroups", alias="Action"
    )
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to return with this call. The default value is 100 and the maximum value is 100."""


class ActionDescribeLoadBalancerTargetGroupsRequestDict(TypedDict):
    action: Literal["DescribeLoadBalancerTargetGroups"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    next_token: NotRequired[str]
    max_records: NotRequired[int]
