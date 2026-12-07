from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceleratorTotalMemoryMiBRequest(SdkBaseModel):
    min: Optional[int] = Field(default=UNSET, alias="Min")
    """The memory minimum in MiB."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The memory maximum in MiB."""


class AcceleratorTotalMemoryMiBRequestDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
