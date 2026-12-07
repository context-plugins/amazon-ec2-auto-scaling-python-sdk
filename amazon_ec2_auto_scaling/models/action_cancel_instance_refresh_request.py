from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCancelInstanceRefreshRequest(SdkBaseModel):
    action: Literal["CancelInstanceRefresh"] = Field(default="CancelInstanceRefresh", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    wait_for_transitioning_instances: Optional[bool] = Field(default=UNSET, alias="WaitForTransitioningInstances")
    """When cancelling an instance refresh, this indicates whether to wait for in-flight launches and terminations to
    complete. The default is true. When set to false, Amazon EC2 Auto Scaling cancels the instance refresh without
    waiting for any pending launches or terminations to complete."""


class ActionCancelInstanceRefreshRequestDict(TypedDict):
    action: Literal["CancelInstanceRefresh"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    wait_for_transitioning_instances: NotRequired[bool]
