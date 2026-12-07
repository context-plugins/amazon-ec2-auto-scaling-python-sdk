from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VCpuCountRequest(SdkBaseModel):
    min: int = Field(alias="Min")
    """The minimum number of vCPUs."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum number of vCPUs."""


class VCpuCountRequestDict(TypedDict):
    min: int
    max: NotRequired[int]
