from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteNotificationConfigurationType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    topic_arn: str = Field(alias="TopicARN")
    """The Amazon Resource Name (ARN) of the Amazon SNS topic."""


class DeleteNotificationConfigurationTypeDict(TypedDict):
    auto_scaling_group_name: str
    topic_arn: str
