from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .activity import Activity, ActivityDict


class ActivitiesType(SdkBaseModel):
    activities: list[Activity] = Field(alias="Activities")
    """The scaling activities. Activities are sorted by start time. Activities still in progress are described first."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A string that indicates that the response contains more items than can be returned in a single response. To
    receive additional items, specify this string for the NextToken value when requesting the next set of items. This
    value is null when there are no more items to return."""


class ActivitiesTypeDict(TypedDict):
    activities: list[ActivityDict]
    next_token: NotRequired[str]
