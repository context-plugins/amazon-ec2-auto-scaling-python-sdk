from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceContentionFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceContentionFaultErrorDict(TypedDict):
    message: NotRequired[str]
