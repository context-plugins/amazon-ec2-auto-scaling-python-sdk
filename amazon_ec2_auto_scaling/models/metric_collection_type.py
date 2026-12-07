from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricCollectionType(SdkBaseModel):
    metric: Optional[str] = Field(default=UNSET, alias="Metric")
    """One of the following metrics: GroupMinSize GroupMaxSize GroupDesiredCapacity GroupInServiceInstances
    GroupPendingInstances GroupStandbyInstances GroupTerminatingInstances GroupTotalInstances GroupInServiceCapacity
    GroupPendingCapacity GroupStandbyCapacity GroupTerminatingCapacity GroupTotalCapacity WarmPoolDesiredCapacity
    WarmPoolWarmedCapacity WarmPoolPendingCapacity WarmPoolTerminatingCapacity WarmPoolTotalCapacity
    GroupAndWarmPoolDesiredCapacity GroupAndWarmPoolTotalCapacity"""


class MetricCollectionTypeDict(TypedDict):
    metric: NotRequired[str]
