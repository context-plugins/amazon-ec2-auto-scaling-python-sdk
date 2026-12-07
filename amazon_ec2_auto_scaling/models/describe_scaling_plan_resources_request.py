from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeScalingPlanResourcesRequest(SdkBaseModel):
    scaling_plan_name: str = Field(alias="ScalingPlanName")
    """The name of the scaling plan."""

    scaling_plan_version: int = Field(alias="ScalingPlanVersion")
    """The version number of the scaling plan. Currently, the only valid value is 1."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of scalable resources to return. The value must be between 1 and 50. The default value is
    50."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results."""


class DescribeScalingPlanResourcesRequestDict(TypedDict):
    scaling_plan_name: str
    scaling_plan_version: int
    max_results: NotRequired[int]
    next_token: NotRequired[str]
