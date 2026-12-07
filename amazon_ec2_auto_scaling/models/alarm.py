from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Alarm(SdkBaseModel):
    alarm_name: Optional[str] = Field(default=UNSET, alias="AlarmName")
    """The name of the alarm."""

    alarm_arn: Optional[str] = Field(default=UNSET, alias="AlarmARN")
    """The Amazon Resource Name (ARN) of the alarm."""


class AlarmDict(TypedDict):
    alarm_name: NotRequired[str]
    alarm_arn: NotRequired[str]
