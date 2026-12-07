from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeAutoScalingNotificationTypesRequest(SdkBaseModel):
    action: Literal["DescribeAutoScalingNotificationTypes"] = Field(
        default="DescribeAutoScalingNotificationTypes", alias="Action"
    )
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")


class ActionDescribeAutoScalingNotificationTypesRequestDict(TypedDict):
    action: Literal["DescribeAutoScalingNotificationTypes"]
    version: Literal["2011-01-01"]
