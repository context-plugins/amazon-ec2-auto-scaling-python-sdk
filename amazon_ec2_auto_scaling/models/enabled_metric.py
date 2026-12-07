from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnabledMetric(SdkBaseModel):
    metric: Optional[str] = Field(default=UNSET, alias="Metric")
    """One of the following metrics: GroupMinSize GroupMaxSize GroupDesiredCapacity GroupInServiceInstances
    GroupPendingInstances GroupStandbyInstances GroupTerminatingInstances GroupTotalInstances GroupInServiceCapacity
    GroupPendingCapacity GroupStandbyCapacity GroupTerminatingCapacity GroupTotalCapacity WarmPoolDesiredCapacity
    WarmPoolWarmedCapacity WarmPoolPendingCapacity WarmPoolTerminatingCapacity WarmPoolTotalCapacity
    GroupAndWarmPoolDesiredCapacity GroupAndWarmPoolTotalCapacity For more information, see Amazon CloudWatch metrics
    for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User G"""

    granularity: Optional[str] = Field(default=UNSET, alias="Granularity")
    """The granularity of the metric. The only valid value is 1Minute."""


class EnabledMetricDict(TypedDict):
    metric: NotRequired[str]
    granularity: NotRequired[str]
