from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProcessType(SdkBaseModel):
    process_name: str = Field(alias="ProcessName")
    """One of the following processes: Launch Terminate AddToLoadBalancer AlarmNotification AZRebalance HealthCheck
    InstanceRefresh ReplaceUnhealthy ScheduledActions"""


class ProcessTypeDict(TypedDict):
    process_name: str
