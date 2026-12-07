from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_code import StatusCodeOrStr


class Activity(SdkBaseModel):
    activity_id: str = Field(alias="ActivityId")
    """The ID of the activity."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A friendly, more verbose description of the activity."""

    cause: str = Field(alias="Cause")
    """The reason the activity began."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The start time of the activity."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The end time of the activity."""

    status_code: StatusCodeOrStr = Field(alias="StatusCode")
    """The current status of the activity."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A friendly, more verbose description of the activity status."""

    progress: Optional[int] = Field(default=UNSET, alias="Progress")
    """A value between 0 and 100 that indicates the progress of the activity."""

    details: Optional[str] = Field(default=UNSET, alias="Details")
    """The details about the activity."""

    auto_scaling_group_state: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupState")
    """The state of the Auto Scaling group, which is either InService or Deleted."""

    auto_scaling_group_arn: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupARN")
    """The Amazon Resource Name (ARN) of the Auto Scaling group."""


class ActivityDict(TypedDict):
    activity_id: str
    auto_scaling_group_name: str
    description: NotRequired[str]
    cause: str
    start_time: RFC3339DateTime
    end_time: NotRequired[RFC3339DateTime]
    status_code: StatusCodeOrStr
    status_message: NotRequired[str]
    progress: NotRequired[int]
    details: NotRequired[str]
    auto_scaling_group_state: NotRequired[str]
    auto_scaling_group_arn: NotRequired[str]
