from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionBatchDeleteScheduledActionRequest(SdkBaseModel):
    action: Literal["BatchDeleteScheduledAction"] = Field(default="BatchDeleteScheduledAction", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    scheduled_action_names: list[str] = Field(alias="ScheduledActionNames")
    """The names of the scheduled actions to delete. The maximum number allowed is 50."""


class ActionBatchDeleteScheduledActionRequestDict(TypedDict):
    action: Literal["BatchDeleteScheduledAction"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    scheduled_action_names: list[str]
