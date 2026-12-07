from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapacityDistributionStrategy(str, Enum):
    """If launches fail in an Availability Zone, the following strategies are available. The default is
    balanced-best-effort. balanced-only - If launches fail in an Availability Zone, Auto Scaling will continue to
    attempt to launch in the unhealthy zone to preserve a balanced distribution. balanced-best-effort - If launches fail
    in an Availability Zone, Auto Scaling will attempt to launch in another healthy Availability Zone instead.
    reservations-then-balanced - Auto Scaling will first attempt to launch into your Capacity Reservations, and then
    balance any remaining capacity across healthy Availabili"""

    BALANCED_ONLY = "balanced-only"
    BALANCED_BEST_EFFORT = "balanced-best-effort"
    RESERVATIONS_THEN_BALANCED = "reservations-then-balanced"

    __str__ = str.__str__


CapacityDistributionStrategyOrStr: TypeAlias = Annotated[
    CapacityDistributionStrategy | str, open_enum_validator(CapacityDistributionStrategy)
]
