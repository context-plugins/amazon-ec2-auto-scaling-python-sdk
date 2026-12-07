from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scaling_plan import ScalingPlan, ScalingPlanDict


class DescribeScalingPlansResponse(SdkBaseModel):
    scaling_plans: Optional[list[ScalingPlan]] = Field(default=UNSET, alias="ScalingPlans")
    """Information about the scaling plans."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token required to get the next set of results. This value is null if there are no more results to return."""


class DescribeScalingPlansResponseDict(TypedDict):
    scaling_plans: NotRequired[list[ScalingPlanDict]]
    next_token: NotRequired[str]
