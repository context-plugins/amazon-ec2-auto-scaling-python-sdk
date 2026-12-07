from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeTrafficSourcesRequest(SdkBaseModel):
    action: Literal["DescribeTrafficSources"] = Field(default="DescribeTrafficSources", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    traffic_source_type: Optional[str] = Field(default=UNSET, alias="TrafficSourceType")
    """The traffic source type that you want to describe. The following lists the valid values: elb if the traffic
    source is a Classic Load Balancer. elbv2 if the traffic source is a Application Load Balancer, Gateway Load
    Balancer, or Network Load Balancer. vpc-lattice if the traffic source is VPC Lattice."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to return with this call. The maximum value is 50."""


class ActionDescribeTrafficSourcesRequestDict(TypedDict):
    action: Literal["DescribeTrafficSources"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    traffic_source_type: NotRequired[str]
    next_token: NotRequired[str]
    max_records: NotRequired[int]
