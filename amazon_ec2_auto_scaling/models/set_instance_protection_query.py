from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetInstanceProtectionQuery(SdkBaseModel):
    instance_ids: list[str] = Field(alias="InstanceIds")
    """One or more instance IDs. You can specify up to 50 instances."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    protected_from_scale_in: bool = Field(alias="ProtectedFromScaleIn")
    """Indicates whether the instance is protected from termination by Amazon EC2 Auto Scaling when scaling in."""


class SetInstanceProtectionQueryDict(TypedDict):
    instance_ids: list[str]
    auto_scaling_group_name: str
    protected_from_scale_in: bool
