from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeAccountLimitsRequest(SdkBaseModel):
    action: Literal["DescribeAccountLimits"] = Field(default="DescribeAccountLimits", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")


class ActionDescribeAccountLimitsRequestDict(TypedDict):
    action: Literal["DescribeAccountLimits"]
    version: Literal["2011-01-01"]
