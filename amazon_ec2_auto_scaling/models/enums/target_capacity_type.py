from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetCapacityType(str, Enum):
    ON_DEMAND_CAPACITY_RESERVATION = "on-demand-capacity-reservation"
    CAPACITY_BLOCK = "capacity-block"
    INTERRUPTIBLE_CAPACITY_RESERVATION = "interruptible-capacity-reservation"
    ON_DEMAND = "on-demand"

    __str__ = str.__str__


TargetCapacityTypeOrStr: TypeAlias = Annotated[TargetCapacityType | str, open_enum_validator(TargetCapacityType)]
