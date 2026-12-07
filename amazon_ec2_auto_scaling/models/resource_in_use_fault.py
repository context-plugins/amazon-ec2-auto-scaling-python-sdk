from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceInUseFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceInUseFaultDict(TypedDict):
    message: NotRequired[str]
