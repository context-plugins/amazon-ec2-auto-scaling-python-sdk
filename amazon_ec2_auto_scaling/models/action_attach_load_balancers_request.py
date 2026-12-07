from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionAttachLoadBalancersRequest(SdkBaseModel):
    action: Literal["AttachLoadBalancers"] = Field(default="AttachLoadBalancers", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    load_balancer_names: list[str] = Field(alias="LoadBalancerNames")
    """The names of the load balancers. You can specify up to 10 load balancers."""


class ActionAttachLoadBalancersRequestDict(TypedDict):
    action: Literal["AttachLoadBalancers"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    load_balancer_names: list[str]
