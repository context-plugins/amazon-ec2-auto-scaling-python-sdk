from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeAutoScalingInstancesRequest(SdkBaseModel):
    action: Literal["DescribeAutoScalingInstances"] = Field(default="DescribeAutoScalingInstances", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances. If you omit this property, all Auto Scaling instances are described. If you specify an
    ID that does not exist, it is ignored with no error. Array Members: Maximum number of 50 items."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Specifies whether to include managed Auto Scaling instances in the response. When set to true (default), the
    response includes managed Auto Scaling instances."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to return with this call. The default value is 50 and the maximum value is 50. A
    response can contain fewer items than the value specified by MaxRecords, even when more items are available. To
    retrieve the additional items, use the NextToken value in a subsequent call rather than relying on the number of
    items in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class ActionDescribeAutoScalingInstancesRequestDict(TypedDict):
    action: Literal["DescribeAutoScalingInstances"]
    version: Literal["2011-01-01"]
    instance_ids: NotRequired[list[str]]
    include_managed_resources: NotRequired[bool]
    max_records: NotRequired[int]
    next_token: NotRequired[str]
