from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StepAdjustment(SdkBaseModel):
    metric_interval_lower_bound: Optional[float] = Field(default=UNSET, alias="MetricIntervalLowerBound")
    """The lower bound for the difference between the alarm threshold and the CloudWatch metric. If the metric value is
    above the breach threshold, the lower bound is inclusive (the metric must be greater than or equal to the threshold
    plus the lower bound). Otherwise, it is exclusive (the metric must be greater than the threshold plus the lower
    bound). A null value indicates negative infinity."""

    metric_interval_upper_bound: Optional[float] = Field(default=UNSET, alias="MetricIntervalUpperBound")
    """The upper bound for the difference between the alarm threshold and the CloudWatch metric. If the metric value is
    above the breach threshold, the upper bound is exclusive (the metric must be less than the threshold plus the upper
    bound). Otherwise, it is inclusive (the metric must be less than or equal to the threshold plus the upper bound). A
    null value indicates positive infinity. The upper bound must be greater than the lower bound."""

    scaling_adjustment: int = Field(alias="ScalingAdjustment")
    """The amount by which to scale, based on the specified adjustment type. A positive value adds to the current
    capacity while a negative number removes from the current capacity. For exact capacity, you must specify a
    non-negative value."""


class StepAdjustmentDict(TypedDict):
    metric_interval_lower_bound: NotRequired[float]
    metric_interval_upper_bound: NotRequired[float]
    scaling_adjustment: int
