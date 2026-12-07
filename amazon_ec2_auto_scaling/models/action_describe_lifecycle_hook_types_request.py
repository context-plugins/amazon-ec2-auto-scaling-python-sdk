from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeLifecycleHookTypesRequest(SdkBaseModel):
    action: Literal["DescribeLifecycleHookTypes"] = Field(default="DescribeLifecycleHookTypes", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")


class ActionDescribeLifecycleHookTypesRequestDict(TypedDict):
    action: Literal["DescribeLifecycleHookTypes"]
    version: Literal["2011-01-01"]
