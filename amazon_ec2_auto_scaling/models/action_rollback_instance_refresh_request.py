from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRollbackInstanceRefreshRequest(SdkBaseModel):
    action: Literal["RollbackInstanceRefresh"] = Field(default="RollbackInstanceRefresh", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""


class ActionRollbackInstanceRefreshRequestDict(TypedDict):
    action: Literal["RollbackInstanceRefresh"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
