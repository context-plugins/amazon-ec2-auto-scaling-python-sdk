from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PoolStateVariantWqrdss(str, Enum):
    """Sets the instance state to transition to after the lifecycle actions are complete. Default is Stopped."""

    STOPPED = "Stopped"
    RUNNING = "Running"
    HIBERNATED = "Hibernated"

    __str__ = str.__str__


PoolStateVariantWqrdssOrStr: TypeAlias = Annotated[
    PoolStateVariantWqrdss | str, open_enum_validator(PoolStateVariantWqrdss)
]
