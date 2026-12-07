from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteAutoScalingGroupType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    force_delete: Optional[bool] = Field(default=UNSET, alias="ForceDelete")
    """Specifies that the group is to be deleted along with all instances associated with the group, without waiting for
    all instances to be terminated. This action also deletes any outstanding lifecycle actions associated with the
    group."""


class DeleteAutoScalingGroupTypeDict(TypedDict):
    auto_scaling_group_name: str
    force_delete: NotRequired[bool]
