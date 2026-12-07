from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeNotificationConfigurationsRequest(SdkBaseModel):
    action: Literal["DescribeNotificationConfigurations"] = Field(
        default="DescribeNotificationConfigurations", alias="Action"
    )
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_names: Optional[list[str]] = Field(default=UNSET, alias="AutoScalingGroupNames")
    """The name of the Auto Scaling group."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Specifies whether to include notification configurations for managed Auto Scaling groups in the response. When
    set to true (default), the response includes notification configurations for managed Auto Scaling groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to return with this call. The default value is 50 and the maximum value is 100. A
    response can contain fewer items than the value specified by MaxRecords, even when more items are available. To
    retrieve the additional items, use the NextToken value in a subsequent call rather than relying on the number of
    items in the response."""


class ActionDescribeNotificationConfigurationsRequestDict(TypedDict):
    action: Literal["DescribeNotificationConfigurations"]
    version: Literal["2011-01-01"]
    auto_scaling_group_names: NotRequired[list[str]]
    include_managed_resources: NotRequired[bool]
    next_token: NotRequired[str]
    max_records: NotRequired[int]
