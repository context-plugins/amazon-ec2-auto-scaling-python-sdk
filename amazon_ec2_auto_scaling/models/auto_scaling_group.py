from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .availability_zone_distribution import AvailabilityZoneDistribution, AvailabilityZoneDistributionDict
from .availability_zone_impairment_policy import AvailabilityZoneImpairmentPolicy, AvailabilityZoneImpairmentPolicyDict
from .capacity_reservation_specification import CapacityReservationSpecification, CapacityReservationSpecificationDict
from .enabled_metric import EnabledMetric, EnabledMetricDict
from .enums.deletion_protection import DeletionProtectionOrStr
from .instance import Instance, InstanceDict
from .instance_lifecycle_policy import InstanceLifecyclePolicy, InstanceLifecyclePolicyDict
from .instance_maintenance_policy import InstanceMaintenancePolicy, InstanceMaintenancePolicyDict
from .launch_template_specification import LaunchTemplateSpecification, LaunchTemplateSpecificationDict
from .mixed_instances_policy import MixedInstancesPolicy, MixedInstancesPolicyDict
from .operator import Operator, OperatorDict
from .suspended_process import SuspendedProcess, SuspendedProcessDict
from .tag_description import TagDescription, TagDescriptionDict
from .traffic_source_identifier import TrafficSourceIdentifier, TrafficSourceIdentifierDict
from .warm_pool_configuration import WarmPoolConfiguration, WarmPoolConfigurationDict


class AutoScalingGroup(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    auto_scaling_group_arn: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupARN")
    """The Amazon Resource Name (ARN) of the Auto Scaling group."""

    launch_configuration_name: Optional[str] = Field(default=UNSET, alias="LaunchConfigurationName")
    """The name of the associated launch configuration for the Auto Scaling group."""

    launch_template: Optional[LaunchTemplateSpecification] = Field(default=UNSET, alias="LaunchTemplate")
    mixed_instances_policy: Optional[MixedInstancesPolicy] = Field(default=UNSET, alias="MixedInstancesPolicy")
    min_size: int = Field(alias="MinSize")
    """The minimum size of the Auto Scaling group."""

    max_size: int = Field(alias="MaxSize")
    """The maximum size of the Auto Scaling group."""

    desired_capacity: int = Field(alias="DesiredCapacity")
    """The desired size of the Auto Scaling group."""

    predicted_capacity: Optional[int] = Field(default=UNSET, alias="PredictedCapacity")
    """The predicted capacity of the group when it has a predictive scaling policy."""

    default_cooldown: int = Field(alias="DefaultCooldown")
    """The duration of the default cooldown period, in seconds, for the Auto Scaling group."""

    availability_zones: list[str] = Field(alias="AvailabilityZones")
    """One or more Availability Zones for the Auto Scaling group."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """The Availability Zone IDs where the Auto Scaling group can launch instances."""

    load_balancer_names: Optional[list[str]] = Field(default=UNSET, alias="LoadBalancerNames")
    """One or more load balancers associated with the group."""

    target_group_arns: Optional[list[str]] = Field(default=UNSET, alias="TargetGroupARNs")
    """The Amazon Resource Names (ARN) of the target groups for your load balancer."""

    health_check_type: str = Field(alias="HealthCheckType")
    """One or more comma-separated health check types for the Auto Scaling group."""

    health_check_grace_period: Optional[int] = Field(default=UNSET, alias="HealthCheckGracePeriod")
    """The duration of the health check grace period, in seconds, for the Auto Scaling group."""

    instances: Optional[list[Instance]] = Field(default=UNSET, alias="Instances")
    """The EC2 instances associated with the Auto Scaling group."""

    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The date and time the Auto Scaling group was created."""

    suspended_processes: Optional[list[SuspendedProcess]] = Field(default=UNSET, alias="SuspendedProcesses")
    """The suspended processes associated with the Auto Scaling group."""

    placement_group: Optional[str] = Field(default=UNSET, alias="PlacementGroup")
    """The name of the placement group into which to launch EC2 instances for the Auto Scaling group."""

    vpc_zone_identifier: Optional[str] = Field(default=UNSET, alias="VPCZoneIdentifier")
    """One or more comma-separated subnet IDs for the Auto Scaling group."""

    enabled_metrics: Optional[list[EnabledMetric]] = Field(default=UNSET, alias="EnabledMetrics")
    """The metrics enabled for the Auto Scaling group."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current state of the Auto Scaling group when the DeleteAutoScalingGroup operation is in progress."""

    tags: Optional[list[TagDescription]] = Field(default=UNSET, alias="Tags")
    """The tags for the Auto Scaling group."""

    termination_policies: Optional[list[str]] = Field(default=UNSET, alias="TerminationPolicies")
    """The termination policies for the Auto Scaling group."""

    new_instances_protected_from_scale_in: Optional[bool] = Field(
        default=UNSET, alias="NewInstancesProtectedFromScaleIn"
    )
    """Indicates whether newly launched EC2 instances are protected from termination when scaling in for the Auto
    Scaling group. For more information about preventing instances from terminating on scale in, see Use instance
    scale-in protection in the Amazon EC2 Auto Scaling User Guide."""

    service_linked_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceLinkedRoleARN")
    """The Amazon Resource Name (ARN) of the service-linked role that the Auto Scaling group uses to call other Amazon
    Web Services on your behalf."""

    max_instance_lifetime: Optional[int] = Field(default=UNSET, alias="MaxInstanceLifetime")
    """The maximum amount of time, in seconds, that an EC2 instance can be in service for the Auto Scaling group."""

    capacity_rebalance: Optional[bool] = Field(default=UNSET, alias="CapacityRebalance")
    """Indicates whether Capacity Rebalancing is enabled."""

    warm_pool_configuration: Optional[WarmPoolConfiguration] = Field(default=UNSET, alias="WarmPoolConfiguration")
    warm_pool_size: Optional[int] = Field(default=UNSET, alias="WarmPoolSize")
    """The current size of the warm pool."""

    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""

    desired_capacity_type: Optional[str] = Field(default=UNSET, alias="DesiredCapacityType")
    """The unit of measurement for the value specified for desired capacity. Amazon EC2 Auto Scaling supports
    DesiredCapacityType for attribute-based instance type selection only."""

    default_instance_warmup: Optional[int] = Field(default=UNSET, alias="DefaultInstanceWarmup")
    """The duration of the default EC2 instance warmup time, in seconds, for the Auto Scaling group."""

    traffic_sources: Optional[list[TrafficSourceIdentifier]] = Field(default=UNSET, alias="TrafficSources")
    """The traffic sources associated with this Auto Scaling group."""

    instance_maintenance_policy: Optional[InstanceMaintenancePolicy] = Field(
        default=UNSET, alias="InstanceMaintenancePolicy"
    )
    deletion_protection: Optional[DeletionProtectionOrStr] = Field(default=UNSET, alias="DeletionProtection")
    """The deletion protection setting for the Auto Scaling group."""

    availability_zone_distribution: Optional[AvailabilityZoneDistribution] = Field(
        default=UNSET, alias="AvailabilityZoneDistribution"
    )
    availability_zone_impairment_policy: Optional[AvailabilityZoneImpairmentPolicy] = Field(
        default=UNSET, alias="AvailabilityZoneImpairmentPolicy"
    )
    capacity_reservation_specification: Optional[CapacityReservationSpecification] = Field(
        default=UNSET, alias="CapacityReservationSpecification"
    )
    instance_lifecycle_policy: Optional[InstanceLifecyclePolicy] = Field(default=UNSET, alias="InstanceLifecyclePolicy")
    operator: Optional[Operator] = Field(default=UNSET, alias="Operator")


class AutoScalingGroupDict(TypedDict):
    auto_scaling_group_name: str
    auto_scaling_group_arn: NotRequired[str]
    launch_configuration_name: NotRequired[str]
    launch_template: NotRequired[LaunchTemplateSpecificationDict]
    mixed_instances_policy: NotRequired[MixedInstancesPolicyDict]
    min_size: int
    max_size: int
    desired_capacity: int
    predicted_capacity: NotRequired[int]
    default_cooldown: int
    availability_zones: list[str]
    availability_zone_ids: NotRequired[list[str]]
    load_balancer_names: NotRequired[list[str]]
    target_group_arns: NotRequired[list[str]]
    health_check_type: str
    health_check_grace_period: NotRequired[int]
    instances: NotRequired[list[InstanceDict]]
    created_time: RFC3339DateTime
    suspended_processes: NotRequired[list[SuspendedProcessDict]]
    placement_group: NotRequired[str]
    vpc_zone_identifier: NotRequired[str]
    enabled_metrics: NotRequired[list[EnabledMetricDict]]
    status: NotRequired[str]
    tags: NotRequired[list[TagDescriptionDict]]
    termination_policies: NotRequired[list[str]]
    new_instances_protected_from_scale_in: NotRequired[bool]
    service_linked_role_arn: NotRequired[str]
    max_instance_lifetime: NotRequired[int]
    capacity_rebalance: NotRequired[bool]
    warm_pool_configuration: NotRequired[WarmPoolConfigurationDict]
    warm_pool_size: NotRequired[int]
    context: NotRequired[str]
    desired_capacity_type: NotRequired[str]
    default_instance_warmup: NotRequired[int]
    traffic_sources: NotRequired[list[TrafficSourceIdentifierDict]]
    instance_maintenance_policy: NotRequired[InstanceMaintenancePolicyDict]
    deletion_protection: NotRequired[DeletionProtectionOrStr]
    availability_zone_distribution: NotRequired[AvailabilityZoneDistributionDict]
    availability_zone_impairment_policy: NotRequired[AvailabilityZoneImpairmentPolicyDict]
    capacity_reservation_specification: NotRequired[CapacityReservationSpecificationDict]
    instance_lifecycle_policy: NotRequired[InstanceLifecyclePolicyDict]
    operator: NotRequired[OperatorDict]
