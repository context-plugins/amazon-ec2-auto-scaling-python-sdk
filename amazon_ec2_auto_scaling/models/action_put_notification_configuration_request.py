from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionPutNotificationConfigurationRequest(SdkBaseModel):
    action: Literal["PutNotificationConfiguration"] = Field(default="PutNotificationConfiguration", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    topic_arn: str = Field(alias="TopicARN")
    """The Amazon Resource Name (ARN) of the Amazon SNS topic."""

    notification_types: list[str] = Field(alias="NotificationTypes")
    """The type of event that causes the notification to be sent. To query the notification types supported by Amazon
    EC2 Auto Scaling, call the DescribeAutoScalingNotificationTypes API."""


class ActionPutNotificationConfigurationRequestDict(TypedDict):
    action: Literal["PutNotificationConfiguration"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    topic_arn: str
    notification_types: list[str]
