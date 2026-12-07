from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteScheduledActionType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    scheduled_action_name: str = Field(alias="ScheduledActionName")
    """The name of the action to delete."""


class DeleteScheduledActionTypeDict(TypedDict):
    auto_scaling_group_name: str
    scheduled_action_name: str
