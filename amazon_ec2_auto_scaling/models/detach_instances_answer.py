from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .activity import Activity, ActivityDict


class DetachInstancesAnswer(SdkBaseModel):
    activities: Optional[list[Activity]] = Field(default=UNSET, alias="Activities")
    """The activities related to detaching the instances from the Auto Scaling group."""


class DetachInstancesAnswerDict(TypedDict):
    activities: NotRequired[list[ActivityDict]]
