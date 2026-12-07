from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagFilter(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The tag key."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The tag values (0 to 20)."""


class TagFilterDict(TypedDict):
    key: NotRequired[str]
    values: NotRequired[list[str]]
