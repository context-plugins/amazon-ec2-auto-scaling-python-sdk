from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scaling_plan_resource import ScalingPlanResource, ScalingPlanResourceDict


class DescribeScalingPlanResourcesResponse(SdkBaseModel):
    scaling_plan_resources: Optional[list[ScalingPlanResource]] = Field(default=UNSET, alias="ScalingPlanResources")
    """Information about the scalable resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token required to get the next set of results. This value is null if there are no more results to return."""


class DescribeScalingPlanResourcesResponseDict(TypedDict):
    scaling_plan_resources: NotRequired[list[ScalingPlanResourceDict]]
    next_token: NotRequired[str]
