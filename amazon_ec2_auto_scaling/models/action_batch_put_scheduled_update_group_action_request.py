from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .scheduled_update_group_action_request import (
    ScheduledUpdateGroupActionRequest,
    ScheduledUpdateGroupActionRequestDict,
)


class ActionBatchPutScheduledUpdateGroupActionRequest(SdkBaseModel):
    action: Literal["BatchPutScheduledUpdateGroupAction"] = Field(
        default="BatchPutScheduledUpdateGroupAction", alias="Action"
    )
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    scheduled_update_group_actions: list[ScheduledUpdateGroupActionRequest] = Field(alias="ScheduledUpdateGroupActions")
    """One or more scheduled actions. The maximum number allowed is 50."""


class ActionBatchPutScheduledUpdateGroupActionRequestDict(TypedDict):
    action: Literal["BatchPutScheduledUpdateGroupAction"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    scheduled_update_group_actions: list[ScheduledUpdateGroupActionRequestDict]
