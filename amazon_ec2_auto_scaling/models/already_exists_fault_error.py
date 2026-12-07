from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class AlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
