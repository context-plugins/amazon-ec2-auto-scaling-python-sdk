from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_balancer_target_group_state import LoadBalancerTargetGroupState, LoadBalancerTargetGroupStateDict


class DescribeLoadBalancerTargetGroupsResponse(SdkBaseModel):
    load_balancer_target_groups: Optional[list[LoadBalancerTargetGroupState]] = Field(
        default=UNSET, alias="LoadBalancerTargetGroups"
    )
    """Information about the target groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A string that indicates that the response contains more items than can be returned in a single response. To
    receive additional items, specify this string for the NextToken value when requesting the next set of items. This
    value is null when there are no more items to return."""


class DescribeLoadBalancerTargetGroupsResponseDict(TypedDict):
    load_balancer_target_groups: NotRequired[list[LoadBalancerTargetGroupStateDict]]
    next_token: NotRequired[str]
