from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteScalingPlanRequest(SdkBaseModel):
    scaling_plan_name: str = Field(alias="ScalingPlanName")
    """The name of the scaling plan."""

    scaling_plan_version: int = Field(alias="ScalingPlanVersion")
    """The version number of the scaling plan. Currently, the only valid value is 1."""


class DeleteScalingPlanRequestDict(TypedDict):
    scaling_plan_name: str
    scaling_plan_version: int
