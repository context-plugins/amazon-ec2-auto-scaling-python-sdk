from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .application_source import ApplicationSource, ApplicationSourceDict
from .enums.status_code_auto_scaling_scaling_plan_api import StatusCodeAutoScalingScalingPlanApiOrStr
from .scaling_instruction import ScalingInstruction, ScalingInstructionDict


class ScalingPlan(SdkBaseModel):
    scaling_plan_name: str = Field(alias="ScalingPlanName")
    """The name of the scaling plan."""

    scaling_plan_version: int = Field(alias="ScalingPlanVersion")
    """The version number of the scaling plan."""

    application_source: ApplicationSource = Field(alias="ApplicationSource")
    scaling_instructions: list[ScalingInstruction] = Field(alias="ScalingInstructions")
    """The scaling instructions."""

    status_code: StatusCodeAutoScalingScalingPlanApiOrStr = Field(alias="StatusCode")
    """The status of the scaling plan. Active - The scaling plan is active. ActiveWithProblems - The scaling plan is
    active, but the scaling configuration for one or more resources could not be applied. CreationInProgress - The
    scaling plan is being created. CreationFailed - The scaling plan could not be created. DeletionInProgress - The
    scaling plan is being deleted. DeletionFailed - The scaling plan could not be deleted. UpdateInProgress - The
    scaling plan is being updated. UpdateFailed - The scaling plan could not be updated."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A simple message about the current status of the scaling plan."""

    status_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StatusStartTime")
    """The Unix time stamp when the scaling plan entered the current status."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The Unix time stamp when the scaling plan was created."""


class ScalingPlanDict(TypedDict):
    scaling_plan_name: str
    scaling_plan_version: int
    application_source: ApplicationSourceDict
    scaling_instructions: list[ScalingInstructionDict]
    status_code: StatusCodeAutoScalingScalingPlanApiOrStr
    status_message: NotRequired[str]
    status_start_time: NotRequired[RFC3339DateTime]
    creation_time: NotRequired[RFC3339DateTime]
