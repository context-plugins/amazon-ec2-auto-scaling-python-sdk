from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryGiBPerVCpuRequest(SdkBaseModel):
    min: Optional[float] = Field(default=UNSET, alias="Min")
    """The memory minimum in GiB."""

    max: Optional[float] = Field(default=UNSET, alias="Max")
    """The memory maximum in GiB."""


class MemoryGiBPerVCpuRequestDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
