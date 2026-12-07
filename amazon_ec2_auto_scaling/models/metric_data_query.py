from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_stat import MetricStat, MetricStatDict


class MetricDataQuery(SdkBaseModel):
    id: str = Field(alias="Id")
    """A short name that identifies the object's results in the response. This name must be unique among all
    MetricDataQuery objects specified for a single scaling policy. If you are performing math expressions on this set of
    data, this name represents that data and can serve as a variable in the mathematical expression. The valid
    characters are letters, numbers, and underscores. The first character must be a lowercase letter."""

    expression: Optional[str] = Field(default=UNSET, alias="Expression")
    """The math expression to perform on the returned data, if this object is performing a math expression. This
    expression can use the Id of the other metrics to refer to those metrics, and can also use the Id of other
    expressions to use the result of those expressions. Conditional: Within each MetricDataQuery object, you must
    specify either Expression or MetricStat, but not both."""

    metric_stat: Optional[MetricStat] = Field(default=UNSET, alias="MetricStat")
    label: Optional[str] = Field(default=UNSET, alias="Label")
    """A human-readable label for this metric or expression. This is especially useful if this is a math expression, so
    that you know what the value represents."""

    return_data: Optional[bool] = Field(default=UNSET, alias="ReturnData")
    """Indicates whether to return the timestamps and raw data values of this metric. If you use any math expressions,
    specify true for this value for only the final math expression that the metric specification is based on. You must
    specify false for ReturnData for all the other metrics and expressions used in the metric specification. If you are
    only retrieving metrics and not performing any math expressions, do not specify anything for ReturnData. This sets
    it to its default (true)."""


class MetricDataQueryDict(TypedDict):
    id: str
    expression: NotRequired[str]
    metric_stat: NotRequired[MetricStatDict]
    label: NotRequired[str]
    return_data: NotRequired[bool]
