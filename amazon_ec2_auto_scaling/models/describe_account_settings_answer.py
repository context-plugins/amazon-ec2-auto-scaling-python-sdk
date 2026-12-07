from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_setting import AccountSetting, AccountSettingDict


class DescribeAccountSettingsAnswer(SdkBaseModel):
    settings: Optional[list[AccountSetting]] = Field(default=UNSET, alias="Settings")
    """Information about the account settings."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A string that indicates that the response contains more items than can be returned in a single response. To
    receive additional items, specify this string for the NextToken value when requesting the next set of items. This
    value is null when there are no more items to return."""


class DescribeAccountSettingsAnswerDict(TypedDict):
    settings: NotRequired[list[AccountSettingDict]]
    next_token: NotRequired[str]
