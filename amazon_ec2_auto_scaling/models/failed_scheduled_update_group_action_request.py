from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailedScheduledUpdateGroupActionRequest(SdkBaseModel):
    scheduled_action_name: str = Field(alias="ScheduledActionName")
    """The name of the scheduled action."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message accompanying the error code."""


class FailedScheduledUpdateGroupActionRequestDict(TypedDict):
    scheduled_action_name: str
    error_code: NotRequired[str]
    error_message: NotRequired[str]
