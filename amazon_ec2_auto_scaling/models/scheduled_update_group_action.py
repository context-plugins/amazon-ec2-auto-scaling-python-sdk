from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ScheduledUpdateGroupAction(SdkBaseModel):
    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    scheduled_action_name: Optional[str] = Field(default=UNSET, alias="ScheduledActionName")
    """The name of the scheduled action."""

    scheduled_action_arn: Optional[str] = Field(default=UNSET, alias="ScheduledActionARN")
    """The Amazon Resource Name (ARN) of the scheduled action."""

    time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Time")
    """This property is no longer used."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time in UTC for this action to start. For example, "2019-06-01T00:00:00Z"."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The date and time in UTC for the recurring schedule to end. For example, "2019-06-01T00:00:00Z"."""

    recurrence: Optional[str] = Field(default=UNSET, alias="Recurrence")
    """The recurring schedule for the action, in Unix cron syntax format. When StartTime and EndTime are specified with
    Recurrence, they form the boundaries of when the recurring action starts and stops."""

    min_size: Optional[int] = Field(default=UNSET, alias="MinSize")
    """The minimum size of the Auto Scaling group."""

    max_size: Optional[int] = Field(default=UNSET, alias="MaxSize")
    """The maximum size of the Auto Scaling group."""

    desired_capacity: Optional[int] = Field(default=UNSET, alias="DesiredCapacity")
    """The desired capacity is the initial capacity of the Auto Scaling group after the scheduled action runs and the
    capacity it attempts to maintain."""

    time_zone: Optional[str] = Field(default=UNSET, alias="TimeZone")
    """The time zone for the cron expression."""


class ScheduledUpdateGroupActionDict(TypedDict):
    auto_scaling_group_name: NotRequired[str]
    scheduled_action_name: NotRequired[str]
    scheduled_action_arn: NotRequired[str]
    time: NotRequired[RFC3339DateTime]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    recurrence: NotRequired[str]
    min_size: NotRequired[int]
    max_size: NotRequired[int]
    desired_capacity: NotRequired[int]
    time_zone: NotRequired[str]
