from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchInstancesError(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type that failed to launch."""

    market_type: Optional[str] = Field(default=UNSET, alias="MarketType")
    """The market type (On-Demand or Spot) that encountered the launch error."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The subnet ID where the instance launch was attempted."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the instance launch was attempted."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The Availability Zone ID where the launch error occurred."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code representing the type of error encountered (e.g., InsufficientInstanceCapacity)."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """A descriptive message providing details about the error encountered during the launch attempt."""


class LaunchInstancesErrorDict(TypedDict):
    instance_type: NotRequired[str]
    market_type: NotRequired[str]
    subnet_id: NotRequired[str]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
