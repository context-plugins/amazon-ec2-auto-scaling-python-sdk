from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_refresh import InstanceRefresh, InstanceRefreshDict


class DescribeInstanceRefreshesAnswer(SdkBaseModel):
    instance_refreshes: Optional[list[InstanceRefresh]] = Field(default=UNSET, alias="InstanceRefreshes")
    """The instance refreshes for the specified group, sorted by creation timestamp in descending order."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A string that indicates that the response contains more items than can be returned in a single response. To
    receive additional items, specify this string for the NextToken value when requesting the next set of items. This
    value is null when there are no more items to return."""


class DescribeInstanceRefreshesAnswerDict(TypedDict):
    instance_refreshes: NotRequired[list[InstanceRefreshDict]]
    next_token: NotRequired[str]
