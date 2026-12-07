from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_requirements import InstanceRequirements, InstanceRequirementsDict
from .launch_template_specification import LaunchTemplateSpecification, LaunchTemplateSpecificationDict


class LaunchTemplateOverrides(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type, such as m3.xlarge. You must specify an instance type that is supported in your requested
    Region and Availability Zones. For more information, see Instance types in the Amazon EC2 User Guide. You can
    specify up to 40 instance types per Auto Scaling group."""

    weighted_capacity: Optional[str] = Field(default=UNSET, alias="WeightedCapacity")
    """If you provide a list of instance types to use, you can specify the number of capacity units provided by each
    instance type in terms of virtual CPUs, memory, storage, throughput, or other relative performance characteristic.
    When a Spot or On-Demand Instance is launched, the capacity units count toward the desired capacity. Amazon EC2 Auto
    Scaling launches instances until the desired capacity is totally fulfilled, even if this results in an overage. For
    example, if there are two units remaining to fulfill capacity, and Amazon EC2 Auto Scaling can only launch an
    instance with a WeightedCapacity"""

    launch_template_specification: Optional[LaunchTemplateSpecification] = Field(
        default=UNSET, alias="LaunchTemplateSpecification"
    )
    instance_requirements: Optional[InstanceRequirements] = Field(default=UNSET, alias="InstanceRequirements")
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the Amazon Machine Image (AMI) to use for instances launched with this override. When using Instance
    Refresh with ReplaceRootVolume strategy, this specifies the AMI for root volume replacement operations. For
    ReplaceRootVolume operations: All overrides in the MixedInstancesPolicy must specify an ImageId The AMI must contain
    only a single root volume Root volume replacement doesn't support multi-volume AMIs"""


class LaunchTemplateOverridesDict(TypedDict):
    instance_type: NotRequired[str]
    weighted_capacity: NotRequired[str]
    launch_template_specification: NotRequired[LaunchTemplateSpecificationDict]
    instance_requirements: NotRequired[InstanceRequirementsDict]
    image_id: NotRequired[str]
