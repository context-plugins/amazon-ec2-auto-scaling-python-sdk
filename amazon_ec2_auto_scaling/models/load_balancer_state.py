from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoadBalancerState(SdkBaseModel):
    load_balancer_name: Optional[str] = Field(default=UNSET, alias="LoadBalancerName")
    """The name of the load balancer."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """One of the following load balancer states: Adding - The Auto Scaling instances are being registered with the load
    balancer. Added - All Auto Scaling instances are registered with the load balancer. InService - At least one Auto
    Scaling instance passed an ELB health check. Note that the load balancer enters this state immediately if you attach
    it in the CreateAutoScalingGroup API call. Removing - The Auto Scaling instances are being deregistered from the
    load balancer. If connection draining is enabled, Elastic Load Balancing waits for in-flight requests to complete
    before deregistering the ins"""


class LoadBalancerStateDict(TypedDict):
    load_balancer_name: NotRequired[str]
    state: NotRequired[str]
