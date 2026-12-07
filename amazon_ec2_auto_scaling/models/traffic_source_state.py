from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrafficSourceState(SdkBaseModel):
    traffic_source: Optional[str] = Field(default=UNSET, alias="TrafficSource")
    """This is replaced by Identifier."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """Describes the current state of a traffic source. The state values are as follows: Adding - The Auto Scaling
    instances are being registered with the load balancer or target group. Added - All Auto Scaling instances are
    registered with the load balancer or target group. InService - For an Elastic Load Balancing load balancer or target
    group, at least one Auto Scaling instance passed an ELB health check. For VPC Lattice, at least one Auto Scaling
    instance passed an VPC_LATTICE health check. Removing - The Auto Scaling instances are being deregistered from the
    load balancer or target group. If con"""

    identifier: Optional[str] = Field(default=UNSET, alias="Identifier")
    """The unique identifier of the traffic source."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """Provides additional context for the value of Identifier. The following lists the valid values: elb if Identifier
    is the name of a Classic Load Balancer. elbv2 if Identifier is the ARN of an Application Load Balancer, Gateway Load
    Balancer, or Network Load Balancer target group. vpc-lattice if Identifier is the ARN of a VPC Lattice target group.
    Required if the identifier is the name of a Classic Load Balancer."""


class TrafficSourceStateDict(TypedDict):
    traffic_source: NotRequired[str]
    state: NotRequired[str]
    identifier: NotRequired[str]
    type_: NotRequired[str]
