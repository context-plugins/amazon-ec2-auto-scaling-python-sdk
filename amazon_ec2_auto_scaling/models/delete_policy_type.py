from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeletePolicyType(SdkBaseModel):
    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    policy_name: str = Field(alias="PolicyName")
    """The name or Amazon Resource Name (ARN) of the policy."""


class DeletePolicyTypeDict(TypedDict):
    auto_scaling_group_name: NotRequired[str]
    policy_name: str
