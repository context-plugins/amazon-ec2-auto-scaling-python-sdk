from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .instance_refresh_progress_details import InstanceRefreshProgressDetails, InstanceRefreshProgressDetailsDict


class RollbackDetails(SdkBaseModel):
    rollback_reason: Optional[str] = Field(default=UNSET, alias="RollbackReason")
    """The reason for this instance refresh rollback (for example, whether a manual or automatic rollback was
    initiated)."""

    rollback_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RollbackStartTime")
    """The date and time at which the rollback began."""

    percentage_complete_on_rollback: Optional[int] = Field(default=UNSET, alias="PercentageCompleteOnRollback")
    """Indicates the value of PercentageComplete at the time the rollback started."""

    instances_to_update_on_rollback: Optional[int] = Field(default=UNSET, alias="InstancesToUpdateOnRollback")
    """Indicates the value of InstancesToUpdate at the time the rollback started."""

    progress_details_on_rollback: Optional[InstanceRefreshProgressDetails] = Field(
        default=UNSET, alias="ProgressDetailsOnRollback"
    )


class RollbackDetailsDict(TypedDict):
    rollback_reason: NotRequired[str]
    rollback_start_time: NotRequired[RFC3339DateTime]
    percentage_complete_on_rollback: NotRequired[int]
    instances_to_update_on_rollback: NotRequired[int]
    progress_details_on_rollback: NotRequired[InstanceRefreshProgressDetailsDict]
