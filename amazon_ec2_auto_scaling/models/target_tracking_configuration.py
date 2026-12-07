from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customized_metric_specification import CustomizedMetricSpecification, CustomizedMetricSpecificationDict
from .predefined_metric_specification import PredefinedMetricSpecification, PredefinedMetricSpecificationDict


class TargetTrackingConfiguration(SdkBaseModel):
    predefined_metric_specification: Optional[PredefinedMetricSpecification] = Field(
        default=UNSET, alias="PredefinedMetricSpecification"
    )
    customized_metric_specification: Optional[CustomizedMetricSpecification] = Field(
        default=UNSET, alias="CustomizedMetricSpecification"
    )
    target_value: float = Field(alias="TargetValue")
    """The target value for the metric. Some metrics are based on a count instead of a percentage, such as the request
    count for an Application Load Balancer or the number of messages in an SQS queue. If the scaling policy specifies
    one of these metrics, specify the target utilization as the optimal average request or message count per instance
    during any one-minute interval."""

    disable_scale_in: Optional[bool] = Field(default=UNSET, alias="DisableScaleIn")
    """Indicates whether scaling in by the target tracking scaling policy is disabled. If scaling in is disabled, the
    target tracking scaling policy doesn't remove instances from the Auto Scaling group. Otherwise, the target tracking
    scaling policy can remove instances from the Auto Scaling group. The default is false."""


class TargetTrackingConfigurationDict(TypedDict):
    predefined_metric_specification: NotRequired[PredefinedMetricSpecificationDict]
    customized_metric_specification: NotRequired[CustomizedMetricSpecificationDict]
    target_value: float
    disable_scale_in: NotRequired[bool]
