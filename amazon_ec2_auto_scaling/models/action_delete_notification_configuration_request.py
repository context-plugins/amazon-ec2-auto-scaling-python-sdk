from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteNotificationConfigurationRequest(SdkBaseModel):
    action: Literal["DeleteNotificationConfiguration"] = Field(
        default="DeleteNotificationConfiguration", alias="Action"
    )
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    topic_arn: str = Field(alias="TopicARN")
    """The Amazon Resource Name (ARN) of the Amazon SNS topic."""


class ActionDeleteNotificationConfigurationRequestDict(TypedDict):
    action: Literal["DeleteNotificationConfiguration"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    topic_arn: str
