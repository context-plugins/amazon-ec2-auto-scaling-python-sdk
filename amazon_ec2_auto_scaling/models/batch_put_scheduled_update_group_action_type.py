from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .scheduled_update_group_action_request import (
    ScheduledUpdateGroupActionRequest,
    ScheduledUpdateGroupActionRequestDict,
)


class BatchPutScheduledUpdateGroupActionType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    scheduled_update_group_actions: list[ScheduledUpdateGroupActionRequest] = Field(alias="ScheduledUpdateGroupActions")
    """One or more scheduled actions. The maximum number allowed is 50."""


class BatchPutScheduledUpdateGroupActionTypeDict(TypedDict):
    auto_scaling_group_name: str
    scheduled_update_group_actions: list[ScheduledUpdateGroupActionRequestDict]
