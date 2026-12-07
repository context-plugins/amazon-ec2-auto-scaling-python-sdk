from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeMetricCollectionTypesRequest(SdkBaseModel):
    action: Literal["DescribeMetricCollectionTypes"] = Field(default="DescribeMetricCollectionTypes", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")


class ActionDescribeMetricCollectionTypesRequestDict(TypedDict):
    action: Literal["DescribeMetricCollectionTypes"]
    version: Literal["2011-01-01"]
