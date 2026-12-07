from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TerminateHookAbandon(str, Enum):
    """Specifies the action when a termination lifecycle hook is abandoned due to failure, timeout, or explicit
    abandonment (calling CompleteLifecycleAction). Set to retain to move instances to a retained state. Set to terminate
    for default termination behavior. Retained instances don't count toward desired capacity and remain until you call
    TerminateInstanceInAutoScalingGroup."""

    RETAIN = "retain"
    TERMINATE = "terminate"

    __str__ = str.__str__


TerminateHookAbandonOrStr: TypeAlias = Annotated[TerminateHookAbandon | str, open_enum_validator(TerminateHookAbandon)]
