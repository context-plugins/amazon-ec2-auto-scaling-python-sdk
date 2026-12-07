from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scaling_policy import ScalingPolicy, ScalingPolicyDict


class PoliciesType(SdkBaseModel):
    scaling_policies: Optional[list[ScalingPolicy]] = Field(default=UNSET, alias="ScalingPolicies")
    """The scaling policies."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A string that indicates that the response contains more items than can be returned in a single response. To
    receive additional items, specify this string for the NextToken value when requesting the next set of items. This
    value is null when there are no more items to return."""


class PoliciesTypeDict(TypedDict):
    scaling_policies: NotRequired[list[ScalingPolicyDict]]
    next_token: NotRequired[str]
