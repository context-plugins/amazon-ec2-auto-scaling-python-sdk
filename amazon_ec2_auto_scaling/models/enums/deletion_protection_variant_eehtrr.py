from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeletionProtectionVariantEehtrr(str, Enum):
    """The deletion protection setting for the Auto Scaling group. This setting helps safeguard your Auto Scaling group
    and its instances by controlling whether the DeleteAutoScalingGroup operation is allowed. When deletion protection
    is enabled, users cannot delete the Auto Scaling group according to the specified protection level until the setting
    is changed back to a less restrictive level. The valid values are none, prevent-force-deletion, and
    prevent-all-deletion. Default: none For more information, see Configure deletion protection for your Amazon EC2 Auto
    Scaling resources in the Amazon EC2 Au"""

    NONE = "none"
    PREVENT_FORCE_DELETION = "prevent-force-deletion"
    PREVENT_ALL_DELETION = "prevent-all-deletion"

    __str__ = str.__str__


DeletionProtectionVariantEehtrrOrStr: TypeAlias = Annotated[
    DeletionProtectionVariantEehtrr | str, open_enum_validator(DeletionProtectionVariantEehtrr)
]
