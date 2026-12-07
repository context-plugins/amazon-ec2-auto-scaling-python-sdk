from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_source_state import TrafficSourceState, TrafficSourceStateDict


class DescribeTrafficSourcesResponse(SdkBaseModel):
    traffic_sources: Optional[list[TrafficSourceState]] = Field(default=UNSET, alias="TrafficSources")
    """Information about the traffic sources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """This string indicates that the response contains more items than can be returned in a single response. To receive
    additional items, specify this string for the NextToken value when requesting the next set of items. This value is
    null when there are no more items to return."""


class DescribeTrafficSourcesResponseDict(TypedDict):
    traffic_sources: NotRequired[list[TrafficSourceStateDict]]
    next_token: NotRequired[str]
