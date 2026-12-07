from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_scheduled_update_group_action_request import (
    FailedScheduledUpdateGroupActionRequest,
    FailedScheduledUpdateGroupActionRequestDict,
)


class BatchDeleteScheduledActionAnswer(SdkBaseModel):
    failed_scheduled_actions: Optional[list[FailedScheduledUpdateGroupActionRequest]] = Field(
        default=UNSET, alias="FailedScheduledActions"
    )
    """The names of the scheduled actions that could not be deleted, including an error message."""


class BatchDeleteScheduledActionAnswerDict(TypedDict):
    failed_scheduled_actions: NotRequired[list[FailedScheduledUpdateGroupActionRequestDict]]
