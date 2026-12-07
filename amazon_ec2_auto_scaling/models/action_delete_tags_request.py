from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionDeleteTagsRequest(SdkBaseModel):
    action: Literal["DeleteTags"] = Field(default="DeleteTags", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    tags: list[TagModel] = Field(alias="Tags")
    """One or more tags."""


class ActionDeleteTagsRequestDict(TypedDict):
    action: Literal["DeleteTags"]
    version: Literal["2011-01-01"]
    tags: list[TagModelDict]
