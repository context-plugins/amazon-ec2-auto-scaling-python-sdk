from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_filter import TagFilter, TagFilterDict


class ApplicationSource(SdkBaseModel):
    cloud_formation_stack_arn: Optional[str] = Field(default=UNSET, alias="CloudFormationStackARN")
    """The Amazon Resource Name (ARN) of a AWS CloudFormation stack."""

    tag_filters: Optional[list[TagFilter]] = Field(default=UNSET, alias="TagFilters")
    """A set of tags (up to 50)."""


class ApplicationSourceDict(TypedDict):
    cloud_formation_stack_arn: NotRequired[str]
    tag_filters: NotRequired[list[TagFilterDict]]
