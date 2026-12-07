from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ScheduledUpdateGroupActionRequest(SdkBaseModel):
    scheduled_action_name: str = Field(alias="ScheduledActionName")
    """The name of the scaling action."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time for the action to start, in YYYY-MM-DDThh:mm:ssZ format in UTC/GMT only and in quotes (for
    example, "2019-06-01T00:00:00Z"). If you specify Recurrence and StartTime, Amazon EC2 Auto Scaling performs the
    action at this time, and then performs the action based on the specified recurrence. If you try to schedule the
    action in the past, Amazon EC2 Auto Scaling returns an error message."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The date and time for the recurring schedule to end, in UTC."""

    recurrence: Optional[str] = Field(default=UNSET, alias="Recurrence")
    """The recurring schedule for the action, in Unix cron syntax format. This format consists of five fields separated
    by white spaces: [Minute] [Hour] [Day_of_Month] [Month_of_Year] [Day_of_Week]. The value must be in quotes (for
    example, "30 0 1 1,6,12 *"). For more information about this format, see Crontab. When StartTime and EndTime are
    specified with Recurrence, they form the boundaries of when the recurring action starts and stops. Cron expressions
    use Universal Coordinated Time (UTC) by default."""

    min_size: Optional[int] = Field(default=UNSET, alias="MinSize")
    """The minimum size of the Auto Scaling group."""

    max_size: Optional[int] = Field(default=UNSET, alias="MaxSize")
    """The maximum size of the Auto Scaling group."""

    desired_capacity: Optional[int] = Field(default=UNSET, alias="DesiredCapacity")
    """The desired capacity is the initial capacity of the Auto Scaling group after the scheduled action runs and the
    capacity it attempts to maintain."""

    time_zone: Optional[str] = Field(default=UNSET, alias="TimeZone")
    """Specifies the time zone for a cron expression. If a time zone is not provided, UTC is used by default. Valid
    values are the canonical names of the IANA time zones, derived from the IANA Time Zone Database (such as Etc/GMT+9
    or Pacific/Tahiti). For more information, see https://en.wikipedia.org/wiki/List_of_tz_database_time_zones."""


class ScheduledUpdateGroupActionRequestDict(TypedDict):
    scheduled_action_name: str
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    recurrence: NotRequired[str]
    min_size: NotRequired[int]
    max_size: NotRequired[int]
    desired_capacity: NotRequired[int]
    time_zone: NotRequired[str]
