from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScalingStatusCode(str, Enum):
    """The scaling status of the resource. Active - The scaling configuration is active. Inactive - The scaling
    configuration is not active because the scaling plan is being created or the scaling configuration could not be
    applied. Check the status message for more information. PartiallyActive - The scaling configuration is partially
    active because the scaling plan is being created or deleted or the scaling configuration could not be fully applied.
    Check the status message for more information."""

    INACTIVE = "Inactive"
    PARTIALLY_ACTIVE = "PartiallyActive"
    ACTIVE = "Active"

    __str__ = str.__str__


ScalingStatusCodeOrStr: TypeAlias = Annotated[ScalingStatusCode | str, open_enum_validator(ScalingStatusCode)]
