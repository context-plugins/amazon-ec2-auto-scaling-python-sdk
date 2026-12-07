from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceRefreshInProgressFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InstanceRefreshInProgressFaultDict(TypedDict):
    message: NotRequired[str]
