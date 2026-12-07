from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TotalLocalStorageGbRequest(SdkBaseModel):
    min: Optional[float] = Field(default=UNSET, alias="Min")
    """The storage minimum in GB."""

    max: Optional[float] = Field(default=UNSET, alias="Max")
    """The storage maximum in GB."""


class TotalLocalStorageGbRequestDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
