from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class DeleteTagsType(SdkBaseModel):
    tags: list[TagModel] = Field(alias="Tags")
    """One or more tags."""


class DeleteTagsTypeDict(TypedDict):
    tags: list[TagModelDict]
