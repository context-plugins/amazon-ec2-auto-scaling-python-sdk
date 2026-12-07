from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_source import ApplicationSource, ApplicationSourceDict
from .scaling_instruction import ScalingInstruction, ScalingInstructionDict


class UpdateScalingPlanRequest(SdkBaseModel):
    scaling_plan_name: str = Field(alias="ScalingPlanName")
    """The name of the scaling plan."""

    scaling_plan_version: int = Field(alias="ScalingPlanVersion")
    """The version number of the scaling plan. The only valid value is 1. Currently, you cannot have multiple scaling
    plan versions."""

    application_source: Optional[ApplicationSource] = Field(default=UNSET, alias="ApplicationSource")
    scaling_instructions: Optional[list[ScalingInstruction]] = Field(default=UNSET, alias="ScalingInstructions")
    """The scaling instructions. For more information, see ScalingInstruction in the AWS Auto Scaling API Reference."""


class UpdateScalingPlanRequestDict(TypedDict):
    scaling_plan_name: str
    scaling_plan_version: int
    application_source: NotRequired[ApplicationSourceDict]
    scaling_instructions: NotRequired[list[ScalingInstructionDict]]
