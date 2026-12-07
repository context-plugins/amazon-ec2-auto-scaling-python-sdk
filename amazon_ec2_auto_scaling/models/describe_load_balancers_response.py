from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_balancer_state import LoadBalancerState, LoadBalancerStateDict


class DescribeLoadBalancersResponse(SdkBaseModel):
    load_balancers: Optional[list[LoadBalancerState]] = Field(default=UNSET, alias="LoadBalancers")
    """The load balancers."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A string that indicates that the response contains more items than can be returned in a single response. To
    receive additional items, specify this string for the NextToken value when requesting the next set of items. This
    value is null when there are no more items to return."""


class DescribeLoadBalancersResponseDict(TypedDict):
    load_balancers: NotRequired[list[LoadBalancerStateDict]]
    next_token: NotRequired[str]
