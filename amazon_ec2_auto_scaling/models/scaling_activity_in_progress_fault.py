from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScalingActivityInProgressFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ScalingActivityInProgressFaultDict(TypedDict):
    message: NotRequired[str]
