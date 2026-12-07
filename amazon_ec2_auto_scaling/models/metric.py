from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_dimension import MetricDimension, MetricDimensionDict


class Metric(SdkBaseModel):
    namespace: str = Field(alias="Namespace")
    """The namespace of the metric. For more information, see the table in Amazon Web Services services that publish
    CloudWatch metrics in the Amazon CloudWatch User Guide."""

    metric_name: str = Field(alias="MetricName")
    """The name of the metric."""

    dimensions: Optional[list[MetricDimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions for the metric. For the list of available dimensions, see the Amazon Web Services documentation
    available from the table in Amazon Web Services services that publish CloudWatch metrics in the Amazon CloudWatch
    User Guide. Conditional: If you published your metric with dimensions, you must specify the same dimensions in your
    scaling policy."""


class MetricDict(TypedDict):
    namespace: str
    metric_name: str
    dimensions: NotRequired[list[MetricDimensionDict]]
