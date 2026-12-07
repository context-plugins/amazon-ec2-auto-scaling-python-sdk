from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifecycleHookSpecification(SdkBaseModel):
    lifecycle_hook_name: str = Field(alias="LifecycleHookName")
    """The name of the lifecycle hook."""

    lifecycle_transition: str = Field(alias="LifecycleTransition")
    """The lifecycle transition. For Auto Scaling groups, there are two major lifecycle transitions. To create a
    lifecycle hook for scale-out events, specify autoscaling:EC2_INSTANCE_LAUNCHING. To create a lifecycle hook for
    scale-in events, specify autoscaling:EC2_INSTANCE_TERMINATING."""

    notification_metadata: Optional[str] = Field(default=UNSET, alias="NotificationMetadata")
    """Additional information that you want to include any time Amazon EC2 Auto Scaling sends a message to the
    notification target."""

    heartbeat_timeout: Optional[int] = Field(default=UNSET, alias="HeartbeatTimeout")
    """The maximum time, in seconds, that can elapse before the lifecycle hook times out. The range is from 30 to 7200
    seconds. The default value is 3600 seconds (1 hour)."""

    default_result: Optional[str] = Field(default=UNSET, alias="DefaultResult")
    """The action the Auto Scaling group takes when the lifecycle hook timeout elapses or if an unexpected failure
    occurs. The default value is ABANDON. Valid values: CONTINUE | ABANDON"""

    notification_target_arn: Optional[str] = Field(default=UNSET, alias="NotificationTargetARN")
    """The Amazon Resource Name (ARN) of the notification target that Amazon EC2 Auto Scaling sends notifications to
    when an instance is in a wait state for the lifecycle hook. You can specify an Amazon SNS topic or an Amazon SQS
    queue."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The ARN of the IAM role that allows the Auto Scaling group to publish to the specified notification target. For
    information about creating this role, see Prepare to add a lifecycle hook to your Auto Scaling group in the Amazon
    EC2 Auto Scaling User Guide. Valid only if the notification target is an Amazon SNS topic or an Amazon SQS queue."""


class LifecycleHookSpecificationDict(TypedDict):
    lifecycle_hook_name: str
    lifecycle_transition: str
    notification_metadata: NotRequired[str]
    heartbeat_timeout: NotRequired[int]
    default_result: NotRequired[str]
    notification_target_arn: NotRequired[str]
    role_arn: NotRequired[str]
