from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .activity import Activity, ActivityDict


class EnterStandbyAnswer(SdkBaseModel):
    activities: Optional[list[Activity]] = Field(default=UNSET, alias="Activities")
    """The activities related to moving instances into Standby mode."""


class EnterStandbyAnswerDict(TypedDict):
    activities: NotRequired[list[ActivityDict]]
