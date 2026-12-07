from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceRefreshLivePoolProgress(SdkBaseModel):
    percentage_complete: Optional[int] = Field(default=UNSET, alias="PercentageComplete")
    """The percentage of instances in the Auto Scaling group that have been replaced. For each instance replacement,
    Amazon EC2 Auto Scaling tracks the instance's health status and warm-up time. When the instance's health status
    changes to healthy and the specified warm-up time passes, the instance is considered updated and is added to the
    percentage complete."""

    instances_to_update: Optional[int] = Field(default=UNSET, alias="InstancesToUpdate")
    """The number of instances remaining to update."""


class InstanceRefreshLivePoolProgressDict(TypedDict):
    percentage_complete: NotRequired[int]
    instances_to_update: NotRequired[int]
