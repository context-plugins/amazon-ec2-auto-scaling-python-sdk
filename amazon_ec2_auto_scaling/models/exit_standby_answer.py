from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .activity import Activity, ActivityDict


class ExitStandbyAnswer(SdkBaseModel):
    activities: Optional[list[Activity]] = Field(default=UNSET, alias="Activities")
    """The activities related to moving instances out of Standby mode."""


class ExitStandbyAnswerDict(TypedDict):
    activities: NotRequired[list[ActivityDict]]
