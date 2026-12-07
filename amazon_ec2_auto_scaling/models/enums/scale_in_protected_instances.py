from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScaleInProtectedInstances(str, Enum):
    """Choose the behavior that you want Amazon EC2 Auto Scaling to use if instances protected from scale in are found.
    The following lists the valid values: Refresh Amazon EC2 Auto Scaling replaces instances that are protected from
    scale in. Ignore Amazon EC2 Auto Scaling ignores instances that are protected from scale in and continues to replace
    instances that are not protected. Wait (default) Amazon EC2 Auto Scaling waits one hour for you to remove scale-in
    protection. Otherwise, the instance refresh will fail."""

    REFRESH = "Refresh"
    IGNORE = "Ignore"
    WAIT = "Wait"

    __str__ = str.__str__


ScaleInProtectedInstancesOrStr: TypeAlias = Annotated[
    ScaleInProtectedInstances | str, open_enum_validator(ScaleInProtectedInstances)
]
