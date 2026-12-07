from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.terminate_hook_abandon import TerminateHookAbandonOrStr


class RetentionTriggers(SdkBaseModel):
    terminate_hook_abandon: Optional[TerminateHookAbandonOrStr] = Field(default=UNSET, alias="TerminateHookAbandon")
    """Specifies the action when a termination lifecycle hook is abandoned due to failure, timeout, or explicit
    abandonment (calling CompleteLifecycleAction). Set to retain to move instances to a retained state. Set to terminate
    for default termination behavior. Retained instances don't count toward desired capacity and remain until you call
    TerminateInstanceInAutoScalingGroup."""


class RetentionTriggersDict(TypedDict):
    terminate_hook_abandon: NotRequired[TerminateHookAbandonOrStr]
