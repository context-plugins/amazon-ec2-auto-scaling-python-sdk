from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .activity import Activity, ActivityDict


class ActivityType(SdkBaseModel):
    activity: Optional[Activity] = Field(default=UNSET, alias="Activity")
    activities: Optional[list[Activity]] = Field(default=UNSET, alias="Activities")
    """The scaling activities related to terminating the instances from the Auto Scaling group."""


class ActivityTypeDict(TypedDict):
    activity: NotRequired[ActivityDict]
    activities: NotRequired[list[ActivityDict]]
