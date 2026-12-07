from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_target import CapacityReservationTarget, CapacityReservationTargetDict
from .enums.capacity_reservation_preference import CapacityReservationPreferenceOrStr


class CapacityReservationSpecification(SdkBaseModel):
    capacity_reservation_preference: Optional[CapacityReservationPreferenceOrStr] = Field(
        default=UNSET, alias="CapacityReservationPreference"
    )
    """The capacity reservation preference. The following options are available: capacity-reservations-only - Auto
    Scaling will only launch instances into a Capacity Reservation or Capacity Reservation resource group. If capacity
    isn't available, instances will fail to launch. capacity-reservations-first - Auto Scaling will try to launch
    instances into a Capacity Reservation or Capacity Reservation resource group first. If capacity isn't available,
    instances will run in On-Demand capacity. none - Auto Scaling will not launch instances into a Capacity Reservation.
    Instances will run in On-Demand capac"""

    capacity_reservation_target: Optional[CapacityReservationTarget] = Field(
        default=UNSET, alias="CapacityReservationTarget"
    )


class CapacityReservationSpecificationDict(TypedDict):
    capacity_reservation_preference: NotRequired[CapacityReservationPreferenceOrStr]
    capacity_reservation_target: NotRequired[CapacityReservationTargetDict]
