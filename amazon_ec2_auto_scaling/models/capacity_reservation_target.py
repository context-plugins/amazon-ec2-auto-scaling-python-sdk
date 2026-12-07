from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityReservationTarget(SdkBaseModel):
    capacity_reservation_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityReservationIds")
    """The Capacity Reservation IDs to launch instances into."""

    capacity_reservation_resource_group_arns: Optional[list[str]] = Field(
        default=UNSET, alias="CapacityReservationResourceGroupArns"
    )
    """The resource group ARNs of the Capacity Reservation to launch instances into."""


class CapacityReservationTargetDict(TypedDict):
    capacity_reservation_ids: NotRequired[list[str]]
    capacity_reservation_resource_group_arns: NotRequired[list[str]]
