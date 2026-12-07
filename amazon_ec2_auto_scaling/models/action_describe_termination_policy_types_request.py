from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeTerminationPolicyTypesRequest(SdkBaseModel):
    action: Literal["DescribeTerminationPolicyTypes"] = Field(default="DescribeTerminationPolicyTypes", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")


class ActionDescribeTerminationPolicyTypesRequestDict(TypedDict):
    action: Literal["DescribeTerminationPolicyTypes"]
    version: Literal["2011-01-01"]
