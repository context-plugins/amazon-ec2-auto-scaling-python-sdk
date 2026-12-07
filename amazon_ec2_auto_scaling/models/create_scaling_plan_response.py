from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateScalingPlanResponse(SdkBaseModel):
    scaling_plan_version: int = Field(alias="ScalingPlanVersion")
    """The version number of the scaling plan. This value is always 1. Currently, you cannot have multiple scaling plan
    versions."""


class CreateScalingPlanResponseDict(TypedDict):
    scaling_plan_version: int
