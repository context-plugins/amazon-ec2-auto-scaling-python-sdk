from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_collection_type import MetricCollectionType, MetricCollectionTypeDict
from .metric_granularity_type import MetricGranularityType, MetricGranularityTypeDict


class DescribeMetricCollectionTypesAnswer(SdkBaseModel):
    metrics: Optional[list[MetricCollectionType]] = Field(default=UNSET, alias="Metrics")
    """The metrics."""

    granularities: Optional[list[MetricGranularityType]] = Field(default=UNSET, alias="Granularities")
    """The granularities for the metrics."""


class DescribeMetricCollectionTypesAnswerDict(TypedDict):
    metrics: NotRequired[list[MetricCollectionTypeDict]]
    granularities: NotRequired[list[MetricGranularityTypeDict]]
