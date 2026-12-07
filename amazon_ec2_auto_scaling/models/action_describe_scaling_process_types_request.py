from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeScalingProcessTypesRequest(SdkBaseModel):
    action: Literal["DescribeScalingProcessTypes"] = Field(default="DescribeScalingProcessTypes", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")


class ActionDescribeScalingProcessTypesRequestDict(TypedDict):
    action: Literal["DescribeScalingProcessTypes"]
    version: Literal["2011-01-01"]
