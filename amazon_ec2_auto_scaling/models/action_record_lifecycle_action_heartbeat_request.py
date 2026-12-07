from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionRecordLifecycleActionHeartbeatRequest(SdkBaseModel):
    action: Literal["RecordLifecycleActionHeartbeat"] = Field(default="RecordLifecycleActionHeartbeat", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    lifecycle_hook_name: str = Field(alias="LifecycleHookName")
    """The name of the lifecycle hook."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    lifecycle_action_token: Optional[str] = Field(default=UNSET, alias="LifecycleActionToken")
    """A token that uniquely identifies a specific lifecycle action associated with an instance. Amazon EC2 Auto Scaling
    sends this token to the notification target that you specified when you created the lifecycle hook."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""


class ActionRecordLifecycleActionHeartbeatRequestDict(TypedDict):
    action: Literal["RecordLifecycleActionHeartbeat"]
    version: Literal["2011-01-01"]
    lifecycle_hook_name: str
    auto_scaling_group_name: str
    lifecycle_action_token: NotRequired[str]
    instance_id: NotRequired[str]
