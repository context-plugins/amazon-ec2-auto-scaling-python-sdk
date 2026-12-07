from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchDeleteScheduledActionType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    scheduled_action_names: list[str] = Field(alias="ScheduledActionNames")
    """The names of the scheduled actions to delete. The maximum number allowed is 50."""


class BatchDeleteScheduledActionTypeDict(TypedDict):
    auto_scaling_group_name: str
    scheduled_action_names: list[str]
