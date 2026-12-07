from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_scheduled_update_group_action_request import (
    FailedScheduledUpdateGroupActionRequest,
    FailedScheduledUpdateGroupActionRequestDict,
)


class BatchPutScheduledUpdateGroupActionAnswer(SdkBaseModel):
    failed_scheduled_update_group_actions: Optional[list[FailedScheduledUpdateGroupActionRequest]] = Field(
        default=UNSET, alias="FailedScheduledUpdateGroupActions"
    )
    """The names of the scheduled actions that could not be created or updated, including an error message."""


class BatchPutScheduledUpdateGroupActionAnswerDict(TypedDict):
    failed_scheduled_update_group_actions: NotRequired[list[FailedScheduledUpdateGroupActionRequestDict]]
