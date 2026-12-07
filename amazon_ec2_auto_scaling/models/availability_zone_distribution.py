from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.capacity_distribution_strategy import CapacityDistributionStrategyOrStr


class AvailabilityZoneDistribution(SdkBaseModel):
    capacity_distribution_strategy: Optional[CapacityDistributionStrategyOrStr] = Field(
        default=UNSET, alias="CapacityDistributionStrategy"
    )
    """If launches fail in an Availability Zone, the following strategies are available. The default is
    balanced-best-effort. balanced-only - If launches fail in an Availability Zone, Auto Scaling will continue to
    attempt to launch in the unhealthy zone to preserve a balanced distribution. balanced-best-effort - If launches fail
    in an Availability Zone, Auto Scaling will attempt to launch in another healthy Availability Zone instead.
    reservations-then-balanced - Auto Scaling will first attempt to launch into your Capacity Reservations, and then
    balance any remaining capacity across healthy Availabili"""


class AvailabilityZoneDistributionDict(TypedDict):
    capacity_distribution_strategy: NotRequired[CapacityDistributionStrategyOrStr]
