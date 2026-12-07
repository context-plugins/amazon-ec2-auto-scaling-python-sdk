from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelInstanceRefreshType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    wait_for_transitioning_instances: Optional[bool] = Field(default=UNSET, alias="WaitForTransitioningInstances")
    """When cancelling an instance refresh, this indicates whether to wait for in-flight launches and terminations to
    complete. The default is true. When set to false, Amazon EC2 Auto Scaling cancels the instance refresh without
    waiting for any pending launches or terminations to complete."""


class CancelInstanceRefreshTypeDict(TypedDict):
    auto_scaling_group_name: str
    wait_for_transitioning_instances: NotRequired[bool]
