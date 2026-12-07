from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoadBalancerTargetGroupState(SdkBaseModel):
    load_balancer_target_group_arn: Optional[str] = Field(default=UNSET, alias="LoadBalancerTargetGroupARN")
    """The Amazon Resource Name (ARN) of the target group."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state of the target group. Adding - The Auto Scaling instances are being registered with the target group.
    Added - All Auto Scaling instances are registered with the target group. InService - At least one Auto Scaling
    instance passed an ELB health check. Note that the target group enters this state immediately if you attach it in
    the CreateAutoScalingGroup API call. Removing - The Auto Scaling instances are being deregistered from the target
    group. If connection draining is enabled, Elastic Load Balancing waits for in-flight requests to complete before
    deregistering the instances. Removed"""


class LoadBalancerTargetGroupStateDict(TypedDict):
    load_balancer_target_group_arn: NotRequired[str]
    state: NotRequired[str]
