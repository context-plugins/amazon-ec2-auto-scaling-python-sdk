from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribePoliciesRequest(SdkBaseModel):
    action: Literal["DescribePolicies"] = Field(default="DescribePolicies", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    policy_names: Optional[list[str]] = Field(default=UNSET, alias="PolicyNames")
    """The names of one or more policies. If you omit this property, all policies are described. If a group name is
    provided, the results are limited to that group. If you specify an unknown policy name, it is ignored with no error.
    Array Members: Maximum number of 50 items."""

    policy_types: Optional[list[str]] = Field(default=UNSET, alias="PolicyTypes")
    """One or more policy types. The valid values are SimpleScaling, StepScaling, TargetTrackingScaling, and
    PredictiveScaling."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Specifies whether to include scaling policies for managed Auto Scaling groups in the response. When set to true
    (default), the response includes scaling policies for managed Auto Scaling groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to be returned with each call. The default value is 50 and the maximum value is 100.
    A response can contain fewer items than the value specified by MaxRecords, even when more items are available. To
    retrieve the additional items, use the NextToken value in a subsequent call rather than relying on the number of
    items in the response."""


class ActionDescribePoliciesRequestDict(TypedDict):
    action: Literal["DescribePolicies"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: NotRequired[str]
    policy_names: NotRequired[list[str]]
    policy_types: NotRequired[list[str]]
    include_managed_resources: NotRequired[bool]
    next_token: NotRequired[str]
    max_records: NotRequired[int]
