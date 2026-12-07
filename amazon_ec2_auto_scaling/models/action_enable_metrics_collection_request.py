from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableMetricsCollectionRequest(SdkBaseModel):
    action: Literal["EnableMetricsCollection"] = Field(default="EnableMetricsCollection", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    metrics: Optional[list[str]] = Field(default=UNSET, alias="Metrics")
    """Identifies the metrics to enable. You can specify one or more of the following metrics: GroupMinSize GroupMaxSize
    GroupDesiredCapacity GroupInServiceInstances GroupPendingInstances GroupStandbyInstances GroupTerminatingInstances
    GroupTotalInstances GroupInServiceCapacity GroupPendingCapacity GroupStandbyCapacity GroupTerminatingCapacity
    GroupTotalCapacity WarmPoolDesiredCapacity WarmPoolWarmedCapacity WarmPoolPendingCapacity
    WarmPoolTerminatingCapacity WarmPoolTotalCapacity GroupAndWarmPoolDesiredCapacity GroupAndWarmPoolTotalCapacity If
    you specify Granularity and don't specify any metrics, a"""

    granularity: str = Field(alias="Granularity")
    """The frequency at which Amazon EC2 Auto Scaling sends aggregated data to CloudWatch. The only valid value is
    1Minute."""


class ActionEnableMetricsCollectionRequestDict(TypedDict):
    action: Literal["EnableMetricsCollection"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    metrics: NotRequired[list[str]]
    granularity: str
