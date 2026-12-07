from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeInstanceRefreshesRequest(SdkBaseModel):
    action: Literal["DescribeInstanceRefreshes"] = Field(default="DescribeInstanceRefreshes", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    instance_refresh_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceRefreshIds")
    """One or more instance refresh IDs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to return with this call. The default value is 50 and the maximum value is 100."""


class ActionDescribeInstanceRefreshesRequestDict(TypedDict):
    action: Literal["DescribeInstanceRefreshes"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    instance_refresh_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_records: NotRequired[int]
