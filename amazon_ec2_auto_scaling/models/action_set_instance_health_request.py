from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionSetInstanceHealthRequest(SdkBaseModel):
    action: Literal["SetInstanceHealth"] = Field(default="SetInstanceHealth", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    health_status: str = Field(alias="HealthStatus")
    """The health status of the instance. Set to Healthy to have the instance remain in service. Set to Unhealthy to
    have the instance be out of service. Amazon EC2 Auto Scaling terminates and replaces the unhealthy instance."""

    should_respect_grace_period: Optional[bool] = Field(default=UNSET, alias="ShouldRespectGracePeriod")
    """If the Auto Scaling group of the specified instance has a HealthCheckGracePeriod specified for the group, by
    default, this call respects the grace period. Set this to False, to have the call not respect the grace period
    associated with the group. For more information about the health check grace period, see Set the health check grace
    period for an Auto Scaling group in the Amazon EC2 Auto Scaling User Guide."""


class ActionSetInstanceHealthRequestDict(TypedDict):
    action: Literal["SetInstanceHealth"]
    version: Literal["2011-01-01"]
    instance_id: str
    health_status: str
    should_respect_grace_period: NotRequired[bool]
