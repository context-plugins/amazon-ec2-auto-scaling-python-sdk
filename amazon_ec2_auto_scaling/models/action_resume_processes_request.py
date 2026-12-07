from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionResumeProcessesRequest(SdkBaseModel):
    action: Literal["ResumeProcesses"] = Field(default="ResumeProcesses", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    scaling_processes: Optional[list[str]] = Field(default=UNSET, alias="ScalingProcesses")
    """One or more of the following processes: Launch Terminate AddToLoadBalancer AlarmNotification AZRebalance
    HealthCheck InstanceRefresh ReplaceUnhealthy ScheduledActions If you omit this property, all processes are
    specified."""


class ActionResumeProcessesRequestDict(TypedDict):
    action: Literal["ResumeProcesses"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    scaling_processes: NotRequired[list[str]]
