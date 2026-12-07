from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionPutLifecycleHookRequest(SdkBaseModel):
    action: Literal["PutLifecycleHook"] = Field(default="PutLifecycleHook", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    lifecycle_hook_name: str = Field(alias="LifecycleHookName")
    """The name of the lifecycle hook."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    lifecycle_transition: Optional[str] = Field(default=UNSET, alias="LifecycleTransition")
    """The lifecycle transition. For Auto Scaling groups, there are two major lifecycle transitions. To create a
    lifecycle hook for scale-out events, specify autoscaling:EC2_INSTANCE_LAUNCHING. To create a lifecycle hook for
    scale-in events, specify autoscaling:EC2_INSTANCE_TERMINATING. Required for new lifecycle hooks, but optional when
    updating existing hooks."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The ARN of the IAM role that allows the Auto Scaling group to publish to the specified notification target. Valid
    only if the notification target is an Amazon SNS topic or an Amazon SQS queue. Required for new lifecycle hooks, but
    optional when updating existing hooks."""

    notification_target_arn: Optional[str] = Field(default=UNSET, alias="NotificationTargetARN")
    """The Amazon Resource Name (ARN) of the notification target that Amazon EC2 Auto Scaling uses to notify you when an
    instance is in a wait state for the lifecycle hook. You can specify either an Amazon SNS topic or an Amazon SQS
    queue. If you specify an empty string, this overrides the current ARN. This operation uses the JSON format when
    sending notifications to an Amazon SQS queue, and an email key-value pair format when sending notifications to an
    Amazon SNS topic. When you specify a notification target, Amazon EC2 Auto Scaling sends it a test message. Test
    messages contain the following addit"""

    notification_metadata: Optional[str] = Field(default=UNSET, alias="NotificationMetadata")
    """Additional information that you want to include any time Amazon EC2 Auto Scaling sends a message to the
    notification target."""

    heartbeat_timeout: Optional[int] = Field(default=UNSET, alias="HeartbeatTimeout")
    """The maximum time, in seconds, that can elapse before the lifecycle hook times out. The range is from 30 to 7200
    seconds. The default value is 3600 seconds (1 hour)."""

    default_result: Optional[str] = Field(default=UNSET, alias="DefaultResult")
    """The action the Auto Scaling group takes when the lifecycle hook timeout elapses or if an unexpected failure
    occurs. The default value is ABANDON. Valid values: CONTINUE | ABANDON"""


class ActionPutLifecycleHookRequestDict(TypedDict):
    action: Literal["PutLifecycleHook"]
    version: Literal["2011-01-01"]
    lifecycle_hook_name: str
    auto_scaling_group_name: str
    lifecycle_transition: NotRequired[str]
    role_arn: NotRequired[str]
    notification_target_arn: NotRequired[str]
    notification_metadata: NotRequired[str]
    heartbeat_timeout: NotRequired[int]
    default_result: NotRequired[str]
