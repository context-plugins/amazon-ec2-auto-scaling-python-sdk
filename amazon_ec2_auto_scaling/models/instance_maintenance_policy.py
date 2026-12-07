from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceMaintenancePolicy(SdkBaseModel):
    min_healthy_percentage: Optional[int] = Field(default=UNSET, alias="MinHealthyPercentage")
    """Specifies the lower threshold as a percentage of the desired capacity of the Auto Scaling group. It represents
    the minimum percentage of the group to keep in service, healthy, and ready to use to support your workload when
    replacing instances. Value range is 0 to 100. To clear a previously set value, specify a value of -1."""

    max_healthy_percentage: Optional[int] = Field(default=UNSET, alias="MaxHealthyPercentage")
    """Specifies the upper threshold as a percentage of the desired capacity of the Auto Scaling group. It represents
    the maximum percentage of the group that can be in service and healthy, or pending, to support your workload when
    replacing instances. Value range is 100 to 200. To clear a previously set value, specify a value of -1. Both
    MinHealthyPercentage and MaxHealthyPercentage must be specified, and the difference between them cannot be greater
    than 100. A large range increases the number of instances that can be replaced at the same time."""


class InstanceMaintenancePolicyDict(TypedDict):
    min_healthy_percentage: NotRequired[int]
    max_healthy_percentage: NotRequired[int]
