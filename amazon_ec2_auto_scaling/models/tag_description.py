from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagDescription(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The name of the group."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of resource. The only supported value is auto-scaling-group."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The tag key."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The tag value."""

    propagate_at_launch: Optional[bool] = Field(default=UNSET, alias="PropagateAtLaunch")
    """Determines whether the tag is added to new instances as they are launched in the group."""


class TagDescriptionDict(TypedDict):
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    key: NotRequired[str]
    value: NotRequired[str]
    propagate_at_launch: NotRequired[bool]
