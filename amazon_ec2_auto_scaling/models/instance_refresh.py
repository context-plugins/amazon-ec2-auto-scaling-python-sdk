from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .desired_configuration import DesiredConfiguration, DesiredConfigurationDict
from .enums.status_auto_scaling_operations_api import StatusAutoScalingOperationsApiOrStr
from .enums.strategy import StrategyOrStr
from .instance_refresh_progress_details import InstanceRefreshProgressDetails, InstanceRefreshProgressDetailsDict
from .refresh_preferences import RefreshPreferences, RefreshPreferencesDict
from .rollback_details import RollbackDetails, RollbackDetailsDict


class InstanceRefresh(SdkBaseModel):
    instance_refresh_id: Optional[str] = Field(default=UNSET, alias="InstanceRefreshId")
    """The instance refresh ID."""

    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    status: Optional[StatusAutoScalingOperationsApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status for the instance refresh operation: Pending - The request was created, but the instance
    refresh has not started. InProgress - An instance refresh is in progress. Successful - An instance refresh completed
    successfully. Failed - An instance refresh failed to complete. You can troubleshoot using the status reason and the
    scaling activities. Cancelling - An ongoing instance refresh is being cancelled. Cancelled - The instance refresh is
    cancelled. RollbackInProgress - An instance refresh is being rolled back. RollbackFailed - The rollback failed to
    complete. You can troubleshoo"""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The explanation for the specific status assigned to this operation."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time at which the instance refresh began."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The date and time at which the instance refresh ended."""

    percentage_complete: Optional[int] = Field(default=UNSET, alias="PercentageComplete")
    """The percentage of the instance refresh that is complete. For each instance replacement, Amazon EC2 Auto Scaling
    tracks the instance's health status and warm-up time. When the instance's health status changes to healthy and the
    specified warm-up time passes, the instance is considered updated and is added to the percentage complete.
    PercentageComplete does not include instances that are replaced during a rollback. This value gradually goes back
    down to zero during a rollback."""

    instances_to_update: Optional[int] = Field(default=UNSET, alias="InstancesToUpdate")
    """The number of instances remaining to update before the instance refresh is complete. If you roll back the
    instance refresh, InstancesToUpdate shows you the number of instances that were not yet updated by the instance
    refresh. Therefore, these instances don't need to be replaced as part of the rollback."""

    progress_details: Optional[InstanceRefreshProgressDetails] = Field(default=UNSET, alias="ProgressDetails")
    preferences: Optional[RefreshPreferences] = Field(default=UNSET, alias="Preferences")
    desired_configuration: Optional[DesiredConfiguration] = Field(default=UNSET, alias="DesiredConfiguration")
    rollback_details: Optional[RollbackDetails] = Field(default=UNSET, alias="RollbackDetails")
    strategy: Optional[StrategyOrStr] = Field(default=UNSET, alias="Strategy")
    """The strategy to use for the instance refresh. This determines how instances in the Auto Scaling group are
    updated. Default is Rolling. Rolling – Terminates instances and launches replacements in batches ReplaceRootVolume –
    Updates instances by replacing only the root volume without terminating the instance"""


class InstanceRefreshDict(TypedDict):
    instance_refresh_id: NotRequired[str]
    auto_scaling_group_name: NotRequired[str]
    status: NotRequired[StatusAutoScalingOperationsApiOrStr]
    status_reason: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    percentage_complete: NotRequired[int]
    instances_to_update: NotRequired[int]
    progress_details: NotRequired[InstanceRefreshProgressDetailsDict]
    preferences: NotRequired[RefreshPreferencesDict]
    desired_configuration: NotRequired[DesiredConfigurationDict]
    rollback_details: NotRequired[RollbackDetailsDict]
    strategy: NotRequired[StrategyOrStr]
