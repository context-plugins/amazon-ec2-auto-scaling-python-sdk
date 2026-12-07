from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_instance_details import AutoScalingInstanceDetails, AutoScalingInstanceDetailsDict


class AutoScalingInstancesType(SdkBaseModel):
    auto_scaling_instances: Optional[list[AutoScalingInstanceDetails]] = Field(
        default=UNSET, alias="AutoScalingInstances"
    )
    """The instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A string that indicates that the response contains more items than can be returned in a single response. To
    receive additional items, specify this string for the NextToken value when requesting the next set of items. This
    value is null when there are no more items to return."""


class AutoScalingInstancesTypeDict(TypedDict):
    auto_scaling_instances: NotRequired[list[AutoScalingInstanceDetailsDict]]
    next_token: NotRequired[str]
