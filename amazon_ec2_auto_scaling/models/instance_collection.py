from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceCollection(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type of the launched instances."""

    market_type: Optional[str] = Field(default=UNSET, alias="MarketType")
    """The market type for the instances (On-Demand or Spot)."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet where the instances were launched."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the instances were launched."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The Availability Zone ID where the instances in this collection were launched."""

    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """A list of instance IDs for the successfully launched instances."""


class InstanceCollectionDict(TypedDict):
    instance_type: NotRequired[str]
    market_type: NotRequired[str]
    subnet_id: NotRequired[str]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    instance_ids: NotRequired[list[str]]
