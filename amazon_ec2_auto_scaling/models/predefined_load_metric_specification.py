from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.predefined_load_metric_type import PredefinedLoadMetricTypeOrStr


class PredefinedLoadMetricSpecification(SdkBaseModel):
    predefined_load_metric_type: PredefinedLoadMetricTypeOrStr = Field(alias="PredefinedLoadMetricType")
    """The metric type."""

    resource_label: Optional[str] = Field(default=UNSET, alias="ResourceLabel")
    """Identifies the resource associated with the metric type. You can't specify a resource label unless the metric
    type is ALBTargetGroupRequestCount and there is a target group for an Application Load Balancer attached to the Auto
    Scaling group. You create the resource label by appending the final portion of the load balancer ARN and the final
    portion of the target group ARN into a single value, separated by a forward slash (/). The format is
    app///targetgroup//, where: app// is the final portion of the load balancer ARN targetgroup// is the final portion
    of the target group ARN. This is an exampl"""


class PredefinedLoadMetricSpecificationDict(TypedDict):
    predefined_load_metric_type: PredefinedLoadMetricTypeOrStr
    resource_label: NotRequired[str]
