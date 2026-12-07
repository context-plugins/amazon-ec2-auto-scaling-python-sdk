from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PoolState(str, Enum):
    """The instance state to transition to after the lifecycle actions are complete."""

    STOPPED = "Stopped"
    RUNNING = "Running"
    HIBERNATED = "Hibernated"

    __str__ = str.__str__


PoolStateOrStr: TypeAlias = Annotated[PoolState | str, open_enum_validator(PoolState)]
