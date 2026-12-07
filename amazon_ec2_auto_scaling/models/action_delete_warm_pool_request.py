from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteWarmPoolRequest(SdkBaseModel):
    action: Literal["DeleteWarmPool"] = Field(default="DeleteWarmPool", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    force_delete: Optional[bool] = Field(default=UNSET, alias="ForceDelete")
    """Specifies that the warm pool is to be deleted along with all of its associated instances, without waiting for all
    instances to be terminated. This parameter also deletes any outstanding lifecycle actions associated with the warm
    pool instances."""


class ActionDeleteWarmPoolRequestDict(TypedDict):
    action: Literal["DeleteWarmPool"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    force_delete: NotRequired[bool]
