from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableMetricsCollectionQuery(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    metrics: Optional[list[str]] = Field(default=UNSET, alias="Metrics")
    """Identifies the metrics to disable. You can specify one or more of the following metrics: GroupMinSize
    GroupMaxSize GroupDesiredCapacity GroupInServiceInstances GroupPendingInstances GroupStandbyInstances
    GroupTerminatingInstances GroupTotalInstances GroupInServiceCapacity GroupPendingCapacity GroupStandbyCapacity
    GroupTerminatingCapacity GroupTotalCapacity WarmPoolDesiredCapacity WarmPoolWarmedCapacity WarmPoolPendingCapacity
    WarmPoolTerminatingCapacity WarmPoolTotalCapacity GroupAndWarmPoolDesiredCapacity GroupAndWarmPoolTotalCapacity If
    you omit this property, all metrics are disabled. For m"""


class DisableMetricsCollectionQueryDict(TypedDict):
    auto_scaling_group_name: str
    metrics: NotRequired[list[str]]
