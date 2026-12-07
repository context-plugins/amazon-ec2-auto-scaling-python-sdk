from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActionDescribeScheduledActionsRequest(SdkBaseModel):
    action: Literal["DescribeScheduledActions"] = Field(default="DescribeScheduledActions", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    scheduled_action_names: Optional[list[str]] = Field(default=UNSET, alias="ScheduledActionNames")
    """The names of one or more scheduled actions. If you omit this property, all scheduled actions are described. If
    you specify an unknown scheduled action, it is ignored with no error. Array Members: Maximum number of 50
    actions."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The earliest scheduled start time to return. If scheduled action names are provided, this property is ignored."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The latest scheduled start time to return. If scheduled action names are provided, this property is ignored."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Specifies whether to include scheduled actions for managed Auto Scaling groups in the response. When set to true
    (default), the response includes scheduled actions for managed Auto Scaling groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to return with this call. The default value is 50 and the maximum value is 100. A
    response can contain fewer items than the value specified by MaxRecords, even when more items are available. To
    retrieve the additional items, use the NextToken value in a subsequent call rather than relying on the number of
    items in the response."""


class ActionDescribeScheduledActionsRequestDict(TypedDict):
    action: Literal["DescribeScheduledActions"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: NotRequired[str]
    scheduled_action_names: NotRequired[list[str]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    include_managed_resources: NotRequired[bool]
    next_token: NotRequired[str]
    max_records: NotRequired[int]
