from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeletePolicyRequest(SdkBaseModel):
    action: Literal["DeletePolicy"] = Field(default="DeletePolicy", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    policy_name: str = Field(alias="PolicyName")
    """The name or Amazon Resource Name (ARN) of the policy."""


class ActionDeletePolicyRequestDict(TypedDict):
    action: Literal["DeletePolicy"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: NotRequired[str]
    policy_name: str
