from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceleratorCountRequest(SdkBaseModel):
    min: Optional[int] = Field(default=UNSET, alias="Min")
    """The minimum value."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum value."""


class AcceleratorCountRequestDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
