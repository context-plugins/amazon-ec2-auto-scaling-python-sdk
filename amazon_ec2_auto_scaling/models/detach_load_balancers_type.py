from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetachLoadBalancersType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    load_balancer_names: list[str] = Field(alias="LoadBalancerNames")
    """The names of the load balancers. You can specify up to 10 load balancers."""


class DetachLoadBalancersTypeDict(TypedDict):
    auto_scaling_group_name: str
    load_balancer_names: list[str]
