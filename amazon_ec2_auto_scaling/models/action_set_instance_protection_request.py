from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionSetInstanceProtectionRequest(SdkBaseModel):
    action: Literal["SetInstanceProtection"] = Field(default="SetInstanceProtection", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    instance_ids: list[str] = Field(alias="InstanceIds")
    """One or more instance IDs. You can specify up to 50 instances."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    protected_from_scale_in: bool = Field(alias="ProtectedFromScaleIn")
    """Indicates whether the instance is protected from termination by Amazon EC2 Auto Scaling when scaling in."""


class ActionSetInstanceProtectionRequestDict(TypedDict):
    action: Literal["SetInstanceProtection"]
    version: Literal["2011-01-01"]
    instance_ids: list[str]
    auto_scaling_group_name: str
    protected_from_scale_in: bool
