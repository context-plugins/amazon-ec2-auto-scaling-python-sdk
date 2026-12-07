from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActiveInstanceRefreshNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ActiveInstanceRefreshNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
