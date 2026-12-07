from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_source import ApplicationSource, ApplicationSourceDict


class DescribeScalingPlansRequest(SdkBaseModel):
    scaling_plan_names: Optional[list[str]] = Field(default=UNSET, alias="ScalingPlanNames")
    """The names of the scaling plans (up to 10). If you specify application sources, you cannot specify scaling plan
    names."""

    scaling_plan_version: Optional[int] = Field(default=UNSET, alias="ScalingPlanVersion")
    """The version number of the scaling plan. Currently, the only valid value is 1. If you specify a scaling plan
    version, you must also specify a scaling plan name."""

    application_sources: Optional[list[ApplicationSource]] = Field(default=UNSET, alias="ApplicationSources")
    """The sources for the applications (up to 10). If you specify scaling plan names, you cannot specify application
    sources."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of scalable resources to return. This value can be between 1 and 50. The default value is
    50."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results."""


class DescribeScalingPlansRequestDict(TypedDict):
    scaling_plan_names: NotRequired[list[str]]
    scaling_plan_version: NotRequired[int]
    application_sources: NotRequired[list[ApplicationSourceDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
