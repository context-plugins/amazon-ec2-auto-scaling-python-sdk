from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeAutoScalingGroupsRequest(SdkBaseModel):
    action: Literal["DescribeAutoScalingGroups"] = Field(default="DescribeAutoScalingGroups", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_names: Optional[list[str]] = Field(default=UNSET, alias="AutoScalingGroupNames")
    """The names of the Auto Scaling groups. By default, you can only specify up to 50 names. You can optionally
    increase this limit using the MaxRecords property. If you omit this property, all Auto Scaling groups are
    described."""

    include_instances: Optional[bool] = Field(default=UNSET, alias="IncludeInstances")
    """Specifies whether to include information about Amazon EC2 instances in the response. When set to true (default),
    the response includes instance details."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Specifies whether to include managed Auto Scaling groups in the response. When set to true (default), the
    response includes managed Auto Scaling groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to return with this call. The default value is 50 and the maximum value is 100. A
    response can contain fewer items than the value specified by MaxRecords, even when more items are available. To
    retrieve the additional items, use the NextToken value in a subsequent call rather than relying on the number of
    items in the response."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters to limit the results based on specific tags."""


class ActionDescribeAutoScalingGroupsRequestDict(TypedDict):
    action: Literal["DescribeAutoScalingGroups"]
    version: Literal["2011-01-01"]
    auto_scaling_group_names: NotRequired[list[str]]
    include_instances: NotRequired[bool]
    include_managed_resources: NotRequired[bool]
    next_token: NotRequired[str]
    max_records: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
