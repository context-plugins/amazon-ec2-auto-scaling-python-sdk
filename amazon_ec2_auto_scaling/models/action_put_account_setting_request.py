from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionPutAccountSettingRequest(SdkBaseModel):
    action: Literal["PutAccountSetting"] = Field(default="PutAccountSetting", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    name: str = Field(alias="Name")
    """The name of the account setting to modify. Each account setting has a unique name that identifies the specific
    feature it controls."""

    value: str = Field(alias="Value")
    """The value for the account setting."""


class ActionPutAccountSettingRequestDict(TypedDict):
    action: Literal["PutAccountSetting"]
    version: Literal["2011-01-01"]
    name: str
    value: str
