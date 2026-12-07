from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScalingActivityInProgressFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ScalingActivityInProgressFaultErrorDict(TypedDict):
    message: NotRequired[str]
