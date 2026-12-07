from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateOrUpdateTagsRequest(SdkBaseModel):
    action: Literal["CreateOrUpdateTags"] = Field(default="CreateOrUpdateTags", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    tags: list[TagModel] = Field(alias="Tags")
    """One or more tags."""


class ActionCreateOrUpdateTagsRequestDict(TypedDict):
    action: Literal["CreateOrUpdateTags"]
    version: Literal["2011-01-01"]
    tags: list[TagModelDict]
