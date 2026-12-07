from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricGranularityType(SdkBaseModel):
    granularity: Optional[str] = Field(default=UNSET, alias="Granularity")
    """The granularity. The only valid value is 1Minute."""


class MetricGranularityTypeDict(TypedDict):
    granularity: NotRequired[str]
