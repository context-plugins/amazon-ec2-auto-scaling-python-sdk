from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotificationConfiguration(SdkBaseModel):
    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    topic_arn: Optional[str] = Field(default=UNSET, alias="TopicARN")
    """The Amazon Resource Name (ARN) of the Amazon SNS topic."""

    notification_type: Optional[str] = Field(default=UNSET, alias="NotificationType")
    """One of the following event notification types: autoscaling:EC2_INSTANCE_LAUNCH
    autoscaling:EC2_INSTANCE_LAUNCH_ERROR autoscaling:EC2_INSTANCE_TERMINATE autoscaling:EC2_INSTANCE_TERMINATE_ERROR
    autoscaling:TEST_NOTIFICATION"""


class NotificationConfigurationDict(TypedDict):
    auto_scaling_group_name: NotRequired[str]
    topic_arn: NotRequired[str]
    notification_type: NotRequired[str]
