from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeAdjustmentTypesRequest(SdkBaseModel):
    action: Literal["DescribeAdjustmentTypes"] = Field(default="DescribeAdjustmentTypes", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")


class ActionDescribeAdjustmentTypesRequestDict(TypedDict):
    action: Literal["DescribeAdjustmentTypes"]
    version: Literal["2011-01-01"]
