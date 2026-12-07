from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeletionProtection(str, Enum):
    """The deletion protection setting for the Auto Scaling group."""

    NONE = "none"
    PREVENT_FORCE_DELETION = "prevent-force-deletion"
    PREVENT_ALL_DELETION = "prevent-all-deletion"

    __str__ = str.__str__


DeletionProtectionOrStr: TypeAlias = Annotated[DeletionProtection | str, open_enum_validator(DeletionProtection)]
