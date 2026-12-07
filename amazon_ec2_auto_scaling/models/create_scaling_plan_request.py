from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .application_source import ApplicationSource, ApplicationSourceDict
from .scaling_instruction import ScalingInstruction, ScalingInstructionDict


class CreateScalingPlanRequest(SdkBaseModel):
    scaling_plan_name: str = Field(alias="ScalingPlanName")
    """The name of the scaling plan. Names cannot contain vertical bars, colons, or forward slashes."""

    application_source: ApplicationSource = Field(alias="ApplicationSource")
    scaling_instructions: list[ScalingInstruction] = Field(alias="ScalingInstructions")
    """The scaling instructions. For more information, see ScalingInstruction in the AWS Auto Scaling API Reference."""


class CreateScalingPlanRequestDict(TypedDict):
    scaling_plan_name: str
    application_source: ApplicationSourceDict
    scaling_instructions: list[ScalingInstructionDict]
