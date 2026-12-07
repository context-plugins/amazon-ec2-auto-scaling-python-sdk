from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutAccountSettingType(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the account setting to modify. Each account setting has a unique name that identifies the specific
    feature it controls."""

    value: str = Field(alias="Value")
    """The value for the account setting."""


class PutAccountSettingTypeDict(TypedDict):
    name: str
    value: str
