from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone_distribution import AvailabilityZoneDistribution, AvailabilityZoneDistributionDict
from .availability_zone_impairment_policy import AvailabilityZoneImpairmentPolicy, AvailabilityZoneImpairmentPolicyDict
from .capacity_reservation_specification import CapacityReservationSpecification, CapacityReservationSpecificationDict
from .enums.deletion_protection_variant_eehtrr import DeletionProtectionVariantEehtrrOrStr
from .instance_lifecycle_policy import InstanceLifecyclePolicy, InstanceLifecyclePolicyDict
from .instance_maintenance_policy import InstanceMaintenancePolicy, InstanceMaintenancePolicyDict
from .launch_template_specification import LaunchTemplateSpecification, LaunchTemplateSpecificationDict
from .mixed_instances_policy import MixedInstancesPolicy, MixedInstancesPolicyDict


class ActionUpdateAutoScalingGroupRequest(SdkBaseModel):
    action: Literal["UpdateAutoScalingGroup"] = Field(default="UpdateAutoScalingGroup", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    launch_configuration_name: Optional[str] = Field(default=UNSET, alias="LaunchConfigurationName")
    """The name of the launch configuration. If you specify LaunchConfigurationName in your update request, you can't
    specify LaunchTemplate or MixedInstancesPolicy."""

    launch_template: Optional[LaunchTemplateSpecification] = Field(default=UNSET, alias="LaunchTemplate")
    mixed_instances_policy: Optional[MixedInstancesPolicy] = Field(default=UNSET, alias="MixedInstancesPolicy")
    min_size: Optional[int] = Field(default=UNSET, alias="MinSize")
    """The minimum size of the Auto Scaling group."""

    max_size: Optional[int] = Field(default=UNSET, alias="MaxSize")
    """The maximum size of the Auto Scaling group. With a mixed instances policy that uses instance weighting, Amazon
    EC2 Auto Scaling may need to go above MaxSize to meet your capacity requirements. In this event, Amazon EC2 Auto
    Scaling will never go above MaxSize by more than your largest instance weight (weights that define how many units
    each instance contributes to the desired capacity of the group)."""

    desired_capacity: Optional[int] = Field(default=UNSET, alias="DesiredCapacity")
    """The desired capacity is the initial capacity of the Auto Scaling group after this operation completes and the
    capacity it attempts to maintain. This number must be greater than or equal to the minimum size of the group and
    less than or equal to the maximum size of the group."""

    default_cooldown: Optional[int] = Field(default=UNSET, alias="DefaultCooldown")
    """Only needed if you use simple scaling policies. The amount of time, in seconds, between one scaling activity
    ending and another one starting due to simple scaling policies. For more information, see Scaling cooldowns for
    Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """One or more Availability Zones for the group."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """A list of Availability Zone IDs for the Auto Scaling group. You cannot specify both AvailabilityZones and
    AvailabilityZoneIds in the same request."""

    health_check_type: Optional[str] = Field(default=UNSET, alias="HealthCheckType")
    """A comma-separated value string of one or more health check types. The valid values are EC2, EBS, ELB, and
    VPC_LATTICE. EC2 is the default health check and cannot be disabled. For more information, see Health checks for
    instances in an Auto Scaling group in the Amazon EC2 Auto Scaling User Guide. Only specify EC2 if you must clear a
    value that was previously set."""

    health_check_grace_period: Optional[int] = Field(default=UNSET, alias="HealthCheckGracePeriod")
    """The amount of time, in seconds, that Amazon EC2 Auto Scaling waits before checking the health status of an EC2
    instance that has come into service and marking it unhealthy due to a failed health check. This is useful if your
    instances do not immediately pass their health checks after they enter the InService state. For more information,
    see Set the health check grace period for an Auto Scaling group in the Amazon EC2 Auto Scaling User Guide."""

    placement_group: Optional[str] = Field(default=UNSET, alias="PlacementGroup")
    """The name of an existing placement group into which to launch your instances. To remove the placement group
    setting, pass an empty string for placement-group. For more information about placement groups, see Placement groups
    in the Amazon EC2 User Guide. A cluster placement group is a logical grouping of instances within a single
    Availability Zone. You cannot specify multiple Availability Zones and a cluster placement group."""

    vpc_zone_identifier: Optional[str] = Field(default=UNSET, alias="VPCZoneIdentifier")
    """A comma-separated list of subnet IDs for a virtual private cloud (VPC). If you specify VPCZoneIdentifier with
    AvailabilityZones, the subnets that you specify must reside in those Availability Zones."""

    termination_policies: Optional[list[str]] = Field(default=UNSET, alias="TerminationPolicies")
    """A policy or a list of policies that are used to select the instances to terminate. The policies are executed in
    the order that you list them. For more information, see Configure termination policies for Amazon EC2 Auto Scaling
    in the Amazon EC2 Auto Scaling User Guide. Valid values: Default | AllocationStrategy | ClosestToNextInstanceHour |
    NewestInstance | OldestInstance | OldestLaunchConfiguration | OldestLaunchTemplate |
    arn:aws:lambda:region:account-id:function:my-function:my-alias"""

    new_instances_protected_from_scale_in: Optional[bool] = Field(
        default=UNSET, alias="NewInstancesProtectedFromScaleIn"
    )
    """Indicates whether newly launched instances are protected from termination by Amazon EC2 Auto Scaling when scaling
    in. For more information about preventing instances from terminating on scale in, see Use instance scale-in
    protection in the Amazon EC2 Auto Scaling User Guide."""

    service_linked_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceLinkedRoleARN")
    """The Amazon Resource Name (ARN) of the service-linked role that the Auto Scaling group uses to call other Amazon
    Web Services on your behalf. For more information, see Service-linked roles in the Amazon EC2 Auto Scaling User
    Guide."""

    max_instance_lifetime: Optional[int] = Field(default=UNSET, alias="MaxInstanceLifetime")
    """The maximum amount of time, in seconds, that an instance can be in service. The default is null. If specified,
    the value must be either 0 or a number equal to or greater than 86,400 seconds (1 day). To clear a previously set
    value, specify a new value of 0. For more information, see Replacing Auto Scaling instances based on maximum
    instance lifetime in the Amazon EC2 Auto Scaling User Guide."""

    capacity_rebalance: Optional[bool] = Field(default=UNSET, alias="CapacityRebalance")
    """Enables or disables Capacity Rebalancing. If Capacity Rebalancing is disabled, proactive replacement of at-risk
    Spot Instances does not occur. For more information, see Capacity Rebalancing in Auto Scaling to replace at-risk
    Spot Instances in the Amazon EC2 Auto Scaling User Guide. To suspend rebalancing across Availability Zones, use the
    SuspendProcesses API."""

    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""

    desired_capacity_type: Optional[str] = Field(default=UNSET, alias="DesiredCapacityType")
    """The unit of measurement for the value specified for desired capacity. Amazon EC2 Auto Scaling supports
    DesiredCapacityType for attribute-based instance type selection only. For more information, see Create a mixed
    instances group using attribute-based instance type selection in the Amazon EC2 Auto Scaling User Guide. By default,
    Amazon EC2 Auto Scaling specifies units, which translates into number of instances. Valid values: units | vcpu |
    memory-mib"""

    default_instance_warmup: Optional[int] = Field(default=UNSET, alias="DefaultInstanceWarmup")
    """The amount of time, in seconds, until a new instance is considered to have finished initializing and resource
    consumption to become stable after it enters the InService state. During an instance refresh, Amazon EC2 Auto
    Scaling waits for the warm-up period after it replaces an instance before it moves on to replacing the next
    instance. Amazon EC2 Auto Scaling also waits for the warm-up period before aggregating the metrics for new instances
    with existing instances in the Amazon CloudWatch metrics that are used for scaling, resulting in more reliable usage
    data. For more information, see Set th"""

    instance_maintenance_policy: Optional[InstanceMaintenancePolicy] = Field(
        default=UNSET, alias="InstanceMaintenancePolicy"
    )
    availability_zone_distribution: Optional[AvailabilityZoneDistribution] = Field(
        default=UNSET, alias="AvailabilityZoneDistribution"
    )
    availability_zone_impairment_policy: Optional[AvailabilityZoneImpairmentPolicy] = Field(
        default=UNSET, alias="AvailabilityZoneImpairmentPolicy"
    )
    skip_zonal_shift_validation: Optional[bool] = Field(default=UNSET, alias="SkipZonalShiftValidation")
    """If you enable zonal shift with cross-zone disabled load balancers, capacity could become imbalanced across
    Availability Zones. To skip the validation, specify true. For more information, see Auto Scaling group zonal shift
    in the Amazon EC2 Auto Scaling User Guide."""

    capacity_reservation_specification: Optional[CapacityReservationSpecification] = Field(
        default=UNSET, alias="CapacityReservationSpecification"
    )
    instance_lifecycle_policy: Optional[InstanceLifecyclePolicy] = Field(default=UNSET, alias="InstanceLifecyclePolicy")
    deletion_protection: Optional[DeletionProtectionVariantEehtrrOrStr] = Field(
        default=UNSET, alias="DeletionProtection"
    )
    """The deletion protection setting for the Auto Scaling group. This setting helps safeguard your Auto Scaling group
    and its instances by controlling whether the DeleteAutoScalingGroup operation is allowed. When deletion protection
    is enabled, users cannot delete the Auto Scaling group according to the specified protection level until the setting
    is changed back to a less restrictive level. The valid values are none, prevent-force-deletion, and
    prevent-all-deletion. Default: none For more information, see Configure deletion protection for your Amazon EC2 Auto
    Scaling resources in the Amazon EC2 Au"""


class ActionUpdateAutoScalingGroupRequestDict(TypedDict):
    action: Literal["UpdateAutoScalingGroup"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    launch_configuration_name: NotRequired[str]
    launch_template: NotRequired[LaunchTemplateSpecificationDict]
    mixed_instances_policy: NotRequired[MixedInstancesPolicyDict]
    min_size: NotRequired[int]
    max_size: NotRequired[int]
    desired_capacity: NotRequired[int]
    default_cooldown: NotRequired[int]
    availability_zones: NotRequired[list[str]]
    availability_zone_ids: NotRequired[list[str]]
    health_check_type: NotRequired[str]
    health_check_grace_period: NotRequired[int]
    placement_group: NotRequired[str]
    vpc_zone_identifier: NotRequired[str]
    termination_policies: NotRequired[list[str]]
    new_instances_protected_from_scale_in: NotRequired[bool]
    service_linked_role_arn: NotRequired[str]
    max_instance_lifetime: NotRequired[int]
    capacity_rebalance: NotRequired[bool]
    context: NotRequired[str]
    desired_capacity_type: NotRequired[str]
    default_instance_warmup: NotRequired[int]
    instance_maintenance_policy: NotRequired[InstanceMaintenancePolicyDict]
    availability_zone_distribution: NotRequired[AvailabilityZoneDistributionDict]
    availability_zone_impairment_policy: NotRequired[AvailabilityZoneImpairmentPolicyDict]
    skip_zonal_shift_validation: NotRequired[bool]
    capacity_reservation_specification: NotRequired[CapacityReservationSpecificationDict]
    instance_lifecycle_policy: NotRequired[InstanceLifecyclePolicyDict]
    deletion_protection: NotRequired[DeletionProtectionVariantEehtrrOrStr]
