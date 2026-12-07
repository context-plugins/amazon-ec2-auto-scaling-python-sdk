from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkBandwidthGbpsRequest(SdkBaseModel):
    min: Optional[float] = Field(default=UNSET, alias="Min")
    """The minimum amount of network bandwidth, in gigabits per second (Gbps)."""

    max: Optional[float] = Field(default=UNSET, alias="Max")
    """The maximum amount of network bandwidth, in gigabits per second (Gbps)."""


class NetworkBandwidthGbpsRequestDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
