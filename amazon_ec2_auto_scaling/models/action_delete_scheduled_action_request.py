from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteScheduledActionRequest(SdkBaseModel):
    action: Literal["DeleteScheduledAction"] = Field(default="DeleteScheduledAction", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    scheduled_action_name: str = Field(alias="ScheduledActionName")
    """The name of the action to delete."""


class ActionDeleteScheduledActionRequestDict(TypedDict):
    action: Literal["DeleteScheduledAction"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    scheduled_action_name: str
