from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeAccountSettingsRequest(SdkBaseModel):
    action: Literal["DescribeAccountSettings"] = Field(default="DescribeAccountSettings", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the account setting to describe. If you omit this parameter, all account settings are described."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to return with this call. The default value is 50 and the maximum value is 100."""


class ActionDescribeAccountSettingsRequestDict(TypedDict):
    action: Literal["DescribeAccountSettings"]
    version: Literal["2011-01-01"]
    name: NotRequired[str]
    next_token: NotRequired[str]
    max_records: NotRequired[int]
