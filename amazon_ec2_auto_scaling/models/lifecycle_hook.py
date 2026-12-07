from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifecycleHook(SdkBaseModel):
    lifecycle_hook_name: Optional[str] = Field(default=UNSET, alias="LifecycleHookName")
    """The name of the lifecycle hook."""

    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group for the lifecycle hook."""

    lifecycle_transition: Optional[str] = Field(default=UNSET, alias="LifecycleTransition")
    """The lifecycle transition. Valid values: autoscaling:EC2_INSTANCE_LAUNCHING |
    autoscaling:EC2_INSTANCE_TERMINATING"""

    notification_target_arn: Optional[str] = Field(default=UNSET, alias="NotificationTargetARN")
    """The ARN of the target that Amazon EC2 Auto Scaling sends notifications to when an instance is in a wait state for
    the lifecycle hook."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The ARN of the IAM role that allows the Auto Scaling group to publish to the specified notification target (an
    Amazon SNS topic or an Amazon SQS queue)."""

    notification_metadata: Optional[str] = Field(default=UNSET, alias="NotificationMetadata")
    """Additional information that is included any time Amazon EC2 Auto Scaling sends a message to the notification
    target."""

    heartbeat_timeout: Optional[int] = Field(default=UNSET, alias="HeartbeatTimeout")
    """The maximum time, in seconds, that can elapse before the lifecycle hook times out. If the lifecycle hook times
    out, Amazon EC2 Auto Scaling performs the action that you specified in the DefaultResult property."""

    global_timeout: Optional[int] = Field(default=UNSET, alias="GlobalTimeout")
    """The maximum time, in seconds, that an instance can remain in a wait state. The maximum is 172800 seconds (48
    hours) or 100 times HeartbeatTimeout, whichever is smaller."""

    default_result: Optional[str] = Field(default=UNSET, alias="DefaultResult")
    """The action the Auto Scaling group takes when the lifecycle hook timeout elapses or if an unexpected failure
    occurs. Valid values: CONTINUE | ABANDON"""


class LifecycleHookDict(TypedDict):
    lifecycle_hook_name: NotRequired[str]
    auto_scaling_group_name: NotRequired[str]
    lifecycle_transition: NotRequired[str]
    notification_target_arn: NotRequired[str]
    role_arn: NotRequired[str]
    notification_metadata: NotRequired[str]
    heartbeat_timeout: NotRequired[int]
    global_timeout: NotRequired[int]
    default_result: NotRequired[str]
