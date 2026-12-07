from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .autoscaling_plans_target_tracking_configuration import (
    AutoscalingPlansTargetTrackingConfiguration,
    AutoscalingPlansTargetTrackingConfigurationDict,
)
from .customized_load_metric_specification import (
    CustomizedLoadMetricSpecification,
    CustomizedLoadMetricSpecificationDict,
)
from .enums.predictive_scaling_max_capacity_behavior import PredictiveScalingMaxCapacityBehaviorOrStr
from .enums.predictive_scaling_mode import PredictiveScalingModeOrStr
from .enums.scalable_dimension_auto_scaling_scaling_plan_api import ScalableDimensionAutoScalingScalingPlanApiOrStr
from .enums.scaling_policy_update_behavior import ScalingPolicyUpdateBehaviorOrStr
from .enums.service_namespace import ServiceNamespaceOrStr
from .predefined_load_metric_specification import (
    PredefinedLoadMetricSpecification,
    PredefinedLoadMetricSpecificationDict,
)


class ScalingInstruction(SdkBaseModel):
    service_namespace: ServiceNamespaceOrStr = Field(alias="ServiceNamespace")
    """The namespace of the AWS service."""

    resource_id: str = Field(alias="ResourceId")
    """The ID of the resource. This string consists of the resource type and unique identifier. Auto Scaling group - The
    resource type is autoScalingGroup and the unique identifier is the name of the Auto Scaling group. Example:
    autoScalingGroup/my-asg. ECS service - The resource type is service and the unique identifier is the cluster name
    and service name. Example: service/default/sample-webapp. Spot Fleet request - The resource type is
    spot-fleet-request and the unique identifier is the Spot Fleet request ID. Example:
    spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE. DynamoDB table - Th"""

    scalable_dimension: ScalableDimensionAutoScalingScalingPlanApiOrStr = Field(alias="ScalableDimension")
    """The scalable dimension associated with the resource. autoscaling:autoScalingGroup:DesiredCapacity - The desired
    capacity of an Auto Scaling group. ecs:service:DesiredCount - The desired task count of an ECS service.
    ec2:spot-fleet-request:TargetCapacity - The target capacity of a Spot Fleet request.
    dynamodb:table:ReadCapacityUnits - The provisioned read capacity for a DynamoDB table.
    dynamodb:table:WriteCapacityUnits - The provisioned write capacity for a DynamoDB table.
    dynamodb:index:ReadCapacityUnits - The provisioned read capacity for a DynamoDB global secondary index.
    dynamodb:index:Writ"""

    min_capacity: int = Field(alias="MinCapacity")
    """The minimum capacity of the resource."""

    max_capacity: int = Field(alias="MaxCapacity")
    """The maximum capacity of the resource. The exception to this upper limit is if you specify a non-default setting
    for PredictiveScalingMaxCapacityBehavior."""

    target_tracking_configurations: list[AutoscalingPlansTargetTrackingConfiguration] = Field(
        alias="TargetTrackingConfigurations"
    )
    """The target tracking configurations (up to 10). Each of these structures must specify a unique scaling metric and
    a target value for the metric."""

    predefined_load_metric_specification: Optional[PredefinedLoadMetricSpecification] = Field(
        default=UNSET, alias="PredefinedLoadMetricSpecification"
    )
    customized_load_metric_specification: Optional[CustomizedLoadMetricSpecification] = Field(
        default=UNSET, alias="CustomizedLoadMetricSpecification"
    )
    scheduled_action_buffer_time: Optional[int] = Field(default=UNSET, alias="ScheduledActionBufferTime")
    """The amount of time, in seconds, to buffer the run time of scheduled scaling actions when scaling out. For
    example, if the forecast says to add capacity at 10:00 AM, and the buffer time is 5 minutes, then the run time of
    the corresponding scheduled scaling action will be 9:55 AM. The intention is to give resources time to be
    provisioned. For example, it can take a few minutes to launch an EC2 instance. The actual amount of time required
    depends on several factors, such as the size of the instance and whether there are startup scripts to complete. The
    value must be less than the forecast interva"""

    predictive_scaling_max_capacity_behavior: Optional[PredictiveScalingMaxCapacityBehaviorOrStr] = Field(
        default=UNSET, alias="PredictiveScalingMaxCapacityBehavior"
    )
    """Defines the behavior that should be applied if the forecast capacity approaches or exceeds the maximum capacity
    specified for the resource. The default value is SetForecastCapacityToMaxCapacity. The following are possible
    values: SetForecastCapacityToMaxCapacity - AWS Auto Scaling cannot scale resource capacity higher than the maximum
    capacity. The maximum capacity is enforced as a hard limit. SetMaxCapacityToForecastCapacity - AWS Auto Scaling may
    scale resource capacity higher than the maximum capacity to equal but not exceed forecast capacity.
    SetMaxCapacityAboveForecastCapacity - AWS Auto"""

    predictive_scaling_max_capacity_buffer: Optional[int] = Field(
        default=UNSET, alias="PredictiveScalingMaxCapacityBuffer"
    )
    """The size of the capacity buffer to use when the forecast capacity is close to or exceeds the maximum capacity.
    The value is specified as a percentage relative to the forecast capacity. For example, if the buffer is 10, this
    means a 10 percent buffer, such that if the forecast capacity is 50, and the maximum capacity is 40, then the
    effective maximum capacity is 55. Only valid when configuring predictive scaling. Required if the
    PredictiveScalingMaxCapacityBehavior is set to SetMaxCapacityAboveForecastCapacity, and cannot be used otherwise.
    The range is 1-100."""

    predictive_scaling_mode: Optional[PredictiveScalingModeOrStr] = Field(default=UNSET, alias="PredictiveScalingMode")
    """The predictive scaling mode. The default value is ForecastAndScale. Otherwise, AWS Auto Scaling forecasts
    capacity but does not create any scheduled scaling actions based on the capacity forecast."""

    scaling_policy_update_behavior: Optional[ScalingPolicyUpdateBehaviorOrStr] = Field(
        default=UNSET, alias="ScalingPolicyUpdateBehavior"
    )
    """Controls whether a resource's externally created scaling policies are kept or replaced. The default value is
    KeepExternalPolicies. If the parameter is set to ReplaceExternalPolicies, any scaling policies that are external to
    AWS Auto Scaling are deleted and new target tracking scaling policies created. Only valid when configuring dynamic
    scaling. Condition: The number of existing policies to be replaced must be less than or equal to 50. If there are
    more than 50 policies to be replaced, AWS Auto Scaling keeps all existing policies and does not create new ones."""

    disable_dynamic_scaling: Optional[bool] = Field(default=UNSET, alias="DisableDynamicScaling")
    """Controls whether dynamic scaling by AWS Auto Scaling is disabled. When dynamic scaling is enabled, AWS Auto
    Scaling creates target tracking scaling policies based on the specified target tracking configurations. The default
    is enabled (false)."""


class ScalingInstructionDict(TypedDict):
    service_namespace: ServiceNamespaceOrStr
    resource_id: str
    scalable_dimension: ScalableDimensionAutoScalingScalingPlanApiOrStr
    min_capacity: int
    max_capacity: int
    target_tracking_configurations: list[AutoscalingPlansTargetTrackingConfigurationDict]
    predefined_load_metric_specification: NotRequired[PredefinedLoadMetricSpecificationDict]
    customized_load_metric_specification: NotRequired[CustomizedLoadMetricSpecificationDict]
    scheduled_action_buffer_time: NotRequired[int]
    predictive_scaling_max_capacity_behavior: NotRequired[PredictiveScalingMaxCapacityBehaviorOrStr]
    predictive_scaling_max_capacity_buffer: NotRequired[int]
    predictive_scaling_mode: NotRequired[PredictiveScalingModeOrStr]
    scaling_policy_update_behavior: NotRequired[ScalingPolicyUpdateBehaviorOrStr]
    disable_dynamic_scaling: NotRequired[bool]
