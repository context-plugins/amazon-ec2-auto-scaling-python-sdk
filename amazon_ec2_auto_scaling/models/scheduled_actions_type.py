from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_update_group_action import ScheduledUpdateGroupAction, ScheduledUpdateGroupActionDict


class ScheduledActionsType(SdkBaseModel):
    scheduled_update_group_actions: Optional[list[ScheduledUpdateGroupAction]] = Field(
        default=UNSET, alias="ScheduledUpdateGroupActions"
    )
    """The scheduled actions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A string that indicates that the response contains more items than can be returned in a single response. To
    receive additional items, specify this string for the NextToken value when requesting the next set of items. This
    value is null when there are no more items to return."""


class ScheduledActionsTypeDict(TypedDict):
    scheduled_update_group_actions: NotRequired[list[ScheduledUpdateGroupActionDict]]
    next_token: NotRequired[str]
