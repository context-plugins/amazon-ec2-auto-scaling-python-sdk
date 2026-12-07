from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionExecutePolicyRequest(SdkBaseModel):
    action: Literal["ExecutePolicy"] = Field(default="ExecutePolicy", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    policy_name: str = Field(alias="PolicyName")
    """The name or ARN of the policy."""

    honor_cooldown: Optional[bool] = Field(default=UNSET, alias="HonorCooldown")
    """Indicates whether Amazon EC2 Auto Scaling waits for the cooldown period to complete before executing the policy.
    Valid only if the policy type is SimpleScaling. For more information, see Scaling cooldowns for Amazon EC2 Auto
    Scaling in the Amazon EC2 Auto Scaling User Guide."""

    metric_value: Optional[float] = Field(default=UNSET, alias="MetricValue")
    """The metric value to compare to BreachThreshold. This enables you to execute a policy of type StepScaling and
    determine which step adjustment to use. For example, if the breach threshold is 50 and you want to use a step
    adjustment with a lower bound of 0 and an upper bound of 10, you can set the metric value to 59. If you specify a
    metric value that doesn't correspond to a step adjustment for the policy, the call returns an error. Required if the
    policy type is StepScaling and not supported otherwise."""

    breach_threshold: Optional[float] = Field(default=UNSET, alias="BreachThreshold")
    """The breach threshold for the alarm. Required if the policy type is StepScaling and not supported otherwise."""


class ActionExecutePolicyRequestDict(TypedDict):
    action: Literal["ExecutePolicy"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: NotRequired[str]
    policy_name: str
    honor_cooldown: NotRequired[bool]
    metric_value: NotRequired[float]
    breach_threshold: NotRequired[float]
