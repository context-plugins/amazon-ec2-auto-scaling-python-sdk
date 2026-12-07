from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryMiBRequest(SdkBaseModel):
    min: int = Field(alias="Min")
    """The memory minimum in MiB."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The memory maximum in MiB."""


class MemoryMiBRequestDict(TypedDict):
    min: int
    max: NotRequired[int]
