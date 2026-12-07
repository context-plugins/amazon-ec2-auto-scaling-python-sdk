from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeTerminationPolicyTypesAnswer(SdkBaseModel):
    termination_policy_types: Optional[list[str]] = Field(default=UNSET, alias="TerminationPolicyTypes")
    """The termination policies supported by Amazon EC2 Auto Scaling: OldestInstance, OldestLaunchConfiguration,
    NewestInstance, ClosestToNextInstanceHour, Default, OldestLaunchTemplate, and AllocationStrategy."""


class DescribeTerminationPolicyTypesAnswerDict(TypedDict):
    termination_policy_types: NotRequired[list[str]]
