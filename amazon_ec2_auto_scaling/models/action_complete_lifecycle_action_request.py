from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCompleteLifecycleActionRequest(SdkBaseModel):
    action: Literal["CompleteLifecycleAction"] = Field(default="CompleteLifecycleAction", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    lifecycle_hook_name: str = Field(alias="LifecycleHookName")
    """The name of the lifecycle hook."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    lifecycle_action_token: Optional[str] = Field(default=UNSET, alias="LifecycleActionToken")
    """A universally unique identifier (UUID) that identifies a specific lifecycle action associated with an instance.
    Amazon EC2 Auto Scaling sends this token to the notification target you specified when you created the lifecycle
    hook."""

    lifecycle_action_result: str = Field(alias="LifecycleActionResult")
    """The action for the group to take. You can specify either CONTINUE or ABANDON."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""


class ActionCompleteLifecycleActionRequestDict(TypedDict):
    action: Literal["CompleteLifecycleAction"]
    version: Literal["2011-01-01"]
    lifecycle_hook_name: str
    auto_scaling_group_name: str
    lifecycle_action_token: NotRequired[str]
    lifecycle_action_result: str
    instance_id: NotRequired[str]
