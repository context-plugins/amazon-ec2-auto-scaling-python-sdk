from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActionPutScheduledUpdateGroupActionRequest(SdkBaseModel):
    action: Literal["PutScheduledUpdateGroupAction"] = Field(default="PutScheduledUpdateGroupAction", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    scheduled_action_name: str = Field(alias="ScheduledActionName")
    """The name of this scaling action."""

    time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Time")
    """This property is no longer used."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time for this action to start, in YYYY-MM-DDThh:mm:ssZ format in UTC/GMT only and in quotes (for
    example, "2021-06-01T00:00:00Z"). If you specify Recurrence and StartTime, Amazon EC2 Auto Scaling performs the
    action at this time, and then performs the action based on the specified recurrence."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The date and time for the recurring schedule to end, in UTC. For example, "2021-06-01T00:00:00Z"."""

    recurrence: Optional[str] = Field(default=UNSET, alias="Recurrence")
    """The recurring schedule for this action. This format consists of five fields separated by white spaces: [Minute]
    [Hour] [Day_of_Month] [Month_of_Year] [Day_of_Week]. The value must be in quotes (for example, "30 0 1 1,6,12 *").
    For more information about this format, see Crontab. When StartTime and EndTime are specified with Recurrence, they
    form the boundaries of when the recurring action starts and stops. Cron expressions use Universal Coordinated Time
    (UTC) by default."""

    min_size: Optional[int] = Field(default=UNSET, alias="MinSize")
    """The minimum size of the Auto Scaling group."""

    max_size: Optional[int] = Field(default=UNSET, alias="MaxSize")
    """The maximum size of the Auto Scaling group."""

    desired_capacity: Optional[int] = Field(default=UNSET, alias="DesiredCapacity")
    """The desired capacity is the initial capacity of the Auto Scaling group after the scheduled action runs and the
    capacity it attempts to maintain. It can scale beyond this capacity if you add more scaling conditions. You must
    specify at least one of the following properties: MaxSize, MinSize, or DesiredCapacity."""

    time_zone: Optional[str] = Field(default=UNSET, alias="TimeZone")
    """Specifies the time zone for a cron expression. If a time zone is not provided, UTC is used by default. Valid
    values are the canonical names of the IANA time zones, derived from the IANA Time Zone Database (such as Etc/GMT+9
    or Pacific/Tahiti). For more information, see https://en.wikipedia.org/wiki/List_of_tz_database_time_zones."""


class ActionPutScheduledUpdateGroupActionRequestDict(TypedDict):
    action: Literal["PutScheduledUpdateGroupAction"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    scheduled_action_name: str
    time: NotRequired[RFC3339DateTime]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    recurrence: NotRequired[str]
    min_size: NotRequired[int]
    max_size: NotRequired[int]
    desired_capacity: NotRequired[int]
    time_zone: NotRequired[str]
