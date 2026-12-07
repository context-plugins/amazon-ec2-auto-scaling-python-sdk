from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaxCapacityBreachBehavior(str, Enum):
    """Defines the behavior that should be applied if the forecast capacity approaches or exceeds the maximum capacity
    of the Auto Scaling group. Defaults to HonorMaxCapacity if not specified. The following are possible values:
    HonorMaxCapacity - Amazon EC2 Auto Scaling can't increase the maximum capacity of the group when the forecast
    capacity is close to or exceeds the maximum capacity. IncreaseMaxCapacity - Amazon EC2 Auto Scaling can increase the
    maximum capacity of the group when the forecast capacity is close to or exceeds the maximum capacity. The upper
    limit is determined by the forecasted ca"""

    HONOR_MAX_CAPACITY = "HonorMaxCapacity"
    INCREASE_MAX_CAPACITY = "IncreaseMaxCapacity"

    __str__ = str.__str__


MaxCapacityBreachBehaviorOrStr: TypeAlias = Annotated[
    MaxCapacityBreachBehavior | str, open_enum_validator(MaxCapacityBreachBehavior)
]
