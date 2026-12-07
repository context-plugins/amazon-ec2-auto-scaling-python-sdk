from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeScalingActivitiesRequest(SdkBaseModel):
    action: Literal["DescribeScalingActivities"] = Field(default="DescribeScalingActivities", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    activity_ids: Optional[list[str]] = Field(default=UNSET, alias="ActivityIds")
    """The activity IDs of the desired scaling activities. If unknown activity IDs are requested, they are ignored with
    no error. Only activities started within the last six weeks can be returned regardless of the activity IDs
    specified. If other filters are specified with the request, only results matching all filter criteria can be
    returned. Array Members: Maximum number of 50 IDs."""

    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group. Omitting this property performs an account-wide operation, which can result
    in slower or timed-out requests."""

    include_deleted_groups: Optional[bool] = Field(default=UNSET, alias="IncludeDeletedGroups")
    """Indicates whether to include scaling activity from deleted Auto Scaling groups."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Specifies whether to include scaling activities for managed Auto Scaling groups in the response. When set to true
    (default), the response includes scaling activities for managed Auto Scaling groups."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to return with this call. The default value is 100 and the maximum value is 100. A
    response can contain fewer items than the value specified by MaxRecords, even when more items are available. To
    retrieve the additional items, use the NextToken value in a subsequent call rather than relying on the number of
    items in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters to limit the results based on specific criteria. The following filters are supported:
    StartTimeLowerBound - The earliest scaling activities to return based on the activity start time. Scaling activities
    with a start time earlier than this value are not included in the results. Only activities started within the last
    six weeks can be returned regardless of the value specified. StartTimeUpperBound - The latest scaling activities to
    return based on the activity start time. Scaling activities with a start time later than this value are not included
    in the results. Only activiti"""


class ActionDescribeScalingActivitiesRequestDict(TypedDict):
    action: Literal["DescribeScalingActivities"]
    version: Literal["2011-01-01"]
    activity_ids: NotRequired[list[str]]
    auto_scaling_group_name: NotRequired[str]
    include_deleted_groups: NotRequired[bool]
    include_managed_resources: NotRequired[bool]
    max_records: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
