from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchConfigurationNamesType(SdkBaseModel):
    launch_configuration_names: Optional[list[str]] = Field(default=UNSET, alias="LaunchConfigurationNames")
    """The launch configuration names. If you omit this property, all launch configurations are described. Array
    Members: Maximum number of 50 items."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of items to return with this call. The default value is 50 and the maximum value is 100."""


class LaunchConfigurationNamesTypeDict(TypedDict):
    launch_configuration_names: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_records: NotRequired[int]
