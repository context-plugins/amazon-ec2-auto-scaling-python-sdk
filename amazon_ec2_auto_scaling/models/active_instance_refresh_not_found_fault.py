from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActiveInstanceRefreshNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ActiveInstanceRefreshNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
