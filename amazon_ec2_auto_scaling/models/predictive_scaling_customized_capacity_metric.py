from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .metric_data_query import MetricDataQuery, MetricDataQueryDict


class PredictiveScalingCustomizedCapacityMetric(SdkBaseModel):
    metric_data_queries: list[MetricDataQuery] = Field(alias="MetricDataQueries")
    """One or more metric data queries to provide the data points for a capacity metric. Use multiple metric data
    queries only if you are performing a math expression on returned data."""


class PredictiveScalingCustomizedCapacityMetricDict(TypedDict):
    metric_data_queries: list[MetricDataQueryDict]
