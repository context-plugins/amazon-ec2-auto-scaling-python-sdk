from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template_specification import LaunchTemplateSpecification, LaunchTemplateSpecificationDict


class AutoScalingInstanceDetails(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type of the EC2 instance."""

    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group for the instance."""

    availability_zone: str = Field(alias="AvailabilityZone")
    """The Availability Zone for the instance."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The Availability Zone ID where the instance is located."""

    lifecycle_state: str = Field(alias="LifecycleState")
    """The lifecycle state for the instance. The Quarantined state is not used. For more information, see Amazon EC2
    Auto Scaling instance lifecycle in the Amazon EC2 Auto Scaling User Guide. Valid values: Pending | Pending:Wait |
    Pending:Proceed | Quarantined | InService | Terminating | Terminating:Wait | Terminating:Proceed |
    Terminating:Retained | Terminated | Detaching | Detached | EnteringStandby | Standby | ReplacingRootVolume |
    ReplacingRootVolume:Wait | ReplacingRootVolume:Proceed | RootVolumeReplaced | Warmed:Pending | Warmed:Pending:Wait |
    Warmed:Pending:Proceed | Warmed:Pending:Retained |"""

    health_status: str = Field(alias="HealthStatus")
    """The last reported health status of this instance. Healthy means that the instance is healthy and should remain in
    service. Unhealthy means that the instance is unhealthy and Amazon EC2 Auto Scaling should terminate and replace
    it."""

    launch_configuration_name: Optional[str] = Field(default=UNSET, alias="LaunchConfigurationName")
    """The launch configuration used to launch the instance. This value is not available if you attached the instance to
    the Auto Scaling group."""

    launch_template: Optional[LaunchTemplateSpecification] = Field(default=UNSET, alias="LaunchTemplate")
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the Amazon Machine Image (AMI) associated with the instance. This field shows the current AMI ID of the
    instance's root volume. It may differ from the original AMI used when the instance was first launched. This field
    appears for: Instances with root volume replacements through Instance Refresh Instances launched with AMI overrides
    This field won't appear for: Existing instances launched from Launch Templates without overrides Existing instances
    that didn’t have their root volume replaced through Instance Refresh"""

    protected_from_scale_in: bool = Field(alias="ProtectedFromScaleIn")
    """Indicates whether the instance is protected from termination by Amazon EC2 Auto Scaling when scaling in."""

    weighted_capacity: Optional[str] = Field(default=UNSET, alias="WeightedCapacity")
    """The number of capacity units contributed by the instance based on its instance type. Valid Range: Minimum value
    of 1. Maximum value of 999."""


class AutoScalingInstanceDetailsDict(TypedDict):
    instance_id: str
    instance_type: NotRequired[str]
    auto_scaling_group_name: str
    availability_zone: str
    availability_zone_id: NotRequired[str]
    lifecycle_state: str
    health_status: str
    launch_configuration_name: NotRequired[str]
    launch_template: NotRequired[LaunchTemplateSpecificationDict]
    image_id: NotRequired[str]
    protected_from_scale_in: bool
    weighted_capacity: NotRequired[str]
