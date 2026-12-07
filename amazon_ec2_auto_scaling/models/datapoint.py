from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Datapoint(SdkBaseModel):
    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The time stamp for the data point in UTC format."""

    value: Optional[float] = Field(default=UNSET, alias="Value")
    """The value of the data point."""


class DatapointDict(TypedDict):
    timestamp: NotRequired[RFC3339DateTime]
    value: NotRequired[float]
