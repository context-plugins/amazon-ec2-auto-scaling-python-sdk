from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapacityReservationPreference(str, Enum):
    """The capacity reservation preference. The following options are available: capacity-reservations-only - Auto
    Scaling will only launch instances into a Capacity Reservation or Capacity Reservation resource group. If capacity
    isn't available, instances will fail to launch. capacity-reservations-first - Auto Scaling will try to launch
    instances into a Capacity Reservation or Capacity Reservation resource group first. If capacity isn't available,
    instances will run in On-Demand capacity. none - Auto Scaling will not launch instances into a Capacity Reservation.
    Instances will run in On-Demand capac"""

    CAPACITY_RESERVATIONS_ONLY = "capacity-reservations-only"
    CAPACITY_RESERVATIONS_FIRST = "capacity-reservations-first"
    NONE = "none"
    DEFAULT = "default"

    __str__ = str.__str__


CapacityReservationPreferenceOrStr: TypeAlias = Annotated[
    CapacityReservationPreference | str, open_enum_validator(CapacityReservationPreference)
]
