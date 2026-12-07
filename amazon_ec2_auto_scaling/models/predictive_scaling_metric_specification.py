from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .predictive_scaling_customized_capacity_metric import (
    PredictiveScalingCustomizedCapacityMetric,
    PredictiveScalingCustomizedCapacityMetricDict,
)
from .predictive_scaling_customized_load_metric import (
    PredictiveScalingCustomizedLoadMetric,
    PredictiveScalingCustomizedLoadMetricDict,
)
from .predictive_scaling_customized_scaling_metric import (
    PredictiveScalingCustomizedScalingMetric,
    PredictiveScalingCustomizedScalingMetricDict,
)
from .predictive_scaling_predefined_load_metric import (
    PredictiveScalingPredefinedLoadMetric,
    PredictiveScalingPredefinedLoadMetricDict,
)
from .predictive_scaling_predefined_metric_pair import (
    PredictiveScalingPredefinedMetricPair,
    PredictiveScalingPredefinedMetricPairDict,
)
from .predictive_scaling_predefined_scaling_metric import (
    PredictiveScalingPredefinedScalingMetric,
    PredictiveScalingPredefinedScalingMetricDict,
)


class PredictiveScalingMetricSpecification(SdkBaseModel):
    target_value: float = Field(alias="TargetValue")
    """Specifies the target utilization. Some metrics are based on a count instead of a percentage, such as the request
    count for an Application Load Balancer or the number of messages in an SQS queue. If the scaling policy specifies
    one of these metrics, specify the target utilization as the optimal average request or message count per instance
    during any one-minute interval."""

    predefined_metric_pair_specification: Optional[PredictiveScalingPredefinedMetricPair] = Field(
        default=UNSET, alias="PredefinedMetricPairSpecification"
    )
    predefined_scaling_metric_specification: Optional[PredictiveScalingPredefinedScalingMetric] = Field(
        default=UNSET, alias="PredefinedScalingMetricSpecification"
    )
    predefined_load_metric_specification: Optional[PredictiveScalingPredefinedLoadMetric] = Field(
        default=UNSET, alias="PredefinedLoadMetricSpecification"
    )
    customized_scaling_metric_specification: Optional[PredictiveScalingCustomizedScalingMetric] = Field(
        default=UNSET, alias="CustomizedScalingMetricSpecification"
    )
    customized_load_metric_specification: Optional[PredictiveScalingCustomizedLoadMetric] = Field(
        default=UNSET, alias="CustomizedLoadMetricSpecification"
    )
    customized_capacity_metric_specification: Optional[PredictiveScalingCustomizedCapacityMetric] = Field(
        default=UNSET, alias="CustomizedCapacityMetricSpecification"
    )


class PredictiveScalingMetricSpecificationDict(TypedDict):
    target_value: float
    predefined_metric_pair_specification: NotRequired[PredictiveScalingPredefinedMetricPairDict]
    predefined_scaling_metric_specification: NotRequired[PredictiveScalingPredefinedScalingMetricDict]
    predefined_load_metric_specification: NotRequired[PredictiveScalingPredefinedLoadMetricDict]
    customized_scaling_metric_specification: NotRequired[PredictiveScalingCustomizedScalingMetricDict]
    customized_load_metric_specification: NotRequired[PredictiveScalingCustomizedLoadMetricDict]
    customized_capacity_metric_specification: NotRequired[PredictiveScalingCustomizedCapacityMetricDict]
