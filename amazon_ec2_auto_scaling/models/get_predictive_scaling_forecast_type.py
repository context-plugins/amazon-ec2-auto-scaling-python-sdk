from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class GetPredictiveScalingForecastType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The inclusive start time of the time range for the forecast data to get. At most, the date and time can be one
    year before the current date and time."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The exclusive end time of the time range for the forecast data to get. The maximum time duration between the
    start and end time is 30 days. Although this parameter can accept a date and time that is more than two days in the
    future, the availability of forecast data has limits. Amazon EC2 Auto Scaling only issues forecasts for periods of
    two days in advance."""


class GetPredictiveScalingForecastTypeDict(TypedDict):
    auto_scaling_group_name: str
    policy_name: str
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
