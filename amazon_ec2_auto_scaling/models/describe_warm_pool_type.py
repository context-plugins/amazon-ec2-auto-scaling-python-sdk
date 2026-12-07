from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeWarmPoolType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of instances to return with this call. The maximum value is 50."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of instances to return. (You received this token from a previous call.)"""


class DescribeWarmPoolTypeDict(TypedDict):
    auto_scaling_group_name: str
    max_records: NotRequired[int]
    next_token: NotRequired[str]
