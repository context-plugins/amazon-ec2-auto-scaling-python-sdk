from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RollbackInstanceRefreshType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""


class RollbackInstanceRefreshTypeDict(TypedDict):
    auto_scaling_group_name: str
