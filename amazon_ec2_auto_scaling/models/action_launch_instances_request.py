from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.retry_strategy import RetryStrategyOrStr


class ActionLaunchInstancesRequest(SdkBaseModel):
    action: Literal["LaunchInstances"] = Field(default="LaunchInstances", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group to launch instances into."""

    requested_capacity: int = Field(alias="RequestedCapacity")
    """The number of instances to launch. Although this value can exceed 100 for instance weights, the actual instance
    count is limited to 100 instances per launch."""

    client_token: str = Field(alias="ClientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zones for the instance launch. Must match or be included in the Auto Scaling group's
    Availability Zone configuration. Either AvailabilityZones or SubnetIds must be specified for groups with multiple
    Availability Zone configurations."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """A list of Availability Zone IDs where instances should be launched. Must match or be included in the group's AZ
    configuration. You cannot specify both AvailabilityZones and AvailabilityZoneIds. Required for multi-AZ groups,
    optional for single-AZ groups."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The subnet IDs for the instance launch. Either AvailabilityZones or SubnetIds must be specified. If both are
    specified, the subnets must reside in the specified Availability Zones."""

    retry_strategy: Optional[RetryStrategyOrStr] = Field(default=UNSET, alias="RetryStrategy")
    """Specifies whether to retry asynchronously if the synchronous launch fails. Valid values are NONE (default, no
    async retry) and RETRY_WITH_GROUP_CONFIGURATION (increase desired capacity and retry with group configuration)."""


class ActionLaunchInstancesRequestDict(TypedDict):
    action: Literal["LaunchInstances"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    requested_capacity: int
    client_token: str
    availability_zones: NotRequired[list[str]]
    availability_zone_ids: NotRequired[list[str]]
    subnet_ids: NotRequired[list[str]]
    retry_strategy: NotRequired[RetryStrategyOrStr]
