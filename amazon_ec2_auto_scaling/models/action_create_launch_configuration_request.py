from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .instance_metadata_options import InstanceMetadataOptions, InstanceMetadataOptionsDict
from .instance_monitoring import InstanceMonitoring, InstanceMonitoringDict


class ActionCreateLaunchConfigurationRequest(SdkBaseModel):
    action: Literal["CreateLaunchConfiguration"] = Field(default="CreateLaunchConfiguration", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    launch_configuration_name: str = Field(alias="LaunchConfigurationName")
    """The name of the launch configuration. This name must be unique per Region per account."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the Amazon Machine Image (AMI) that was assigned during registration. For more information, see Find a
    Linux AMI in the Amazon EC2 User Guide. If you specify InstanceId, an ImageId is not required."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair. For more information, see Amazon EC2 key pairs and Amazon EC2 instances in the Amazon
    EC2 User Guide."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """A list that contains the security group IDs to assign to the instances in the Auto Scaling group. For more
    information, see Control traffic to your Amazon Web Services resources using security groups in the Amazon Virtual
    Private Cloud User Guide."""

    classic_link_vpc_id: Optional[str] = Field(default=UNSET, alias="ClassicLinkVPCId")
    """Available for backward compatibility."""

    classic_link_vpc_security_groups: Optional[list[str]] = Field(default=UNSET, alias="ClassicLinkVPCSecurityGroups")
    """Available for backward compatibility."""

    user_data: Optional[str] = Field(default=UNSET, alias="UserData")
    """The user data to make available to the launched EC2 instances. For more information, see Instance metadata and
    user data (Linux) and Instance metadata and user data (Windows). If you are using a command line tool,
    base64-encoding is performed for you, and you can load the text from a file. Otherwise, you must provide
    base64-encoded text. User data is limited to 16 KB."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance to use to create the launch configuration. The new launch configuration derives attributes
    from the instance, except for the block device mapping. To create a launch configuration with a block device mapping
    or override any other instance attributes, specify them as part of the same request. For more information, see
    Create a launch configuration in the Amazon EC2 Auto Scaling User Guide."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """Specifies the instance type of the EC2 instance. For information about available instance types, see Available
    instance types in the Amazon EC2 User Guide. If you specify InstanceId, an InstanceType is not required."""

    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The ID of the kernel associated with the AMI. We recommend that you use PV-GRUB instead of kernels and RAM disks.
    For more information, see User provided kernels in the Amazon EC2 User Guide."""

    ramdisk_id: Optional[str] = Field(default=UNSET, alias="RamdiskId")
    """The ID of the RAM disk to select. We recommend that you use PV-GRUB instead of kernels and RAM disks. For more
    information, see User provided kernels in the Amazon EC2 User Guide."""

    block_device_mappings: Optional[list[BlockDeviceMapping]] = Field(default=UNSET, alias="BlockDeviceMappings")
    """The block device mapping entries that define the block devices to attach to the instances at launch. By default,
    the block devices specified in the block device mapping for the AMI are used. For more information, see Block device
    mappings in the Amazon EC2 User Guide."""

    instance_monitoring: Optional[InstanceMonitoring] = Field(default=UNSET, alias="InstanceMonitoring")
    spot_price: Optional[str] = Field(default=UNSET, alias="SpotPrice")
    """The maximum hourly price to be paid for any Spot Instance launched to fulfill the request. Spot Instances are
    launched when the price you specify exceeds the current Spot price. For more information, see Request Spot Instances
    for fault-tolerant and flexible applications in the Amazon EC2 Auto Scaling User Guide. Valid Range: Minimum value
    of 0.001 When you change your maximum price by creating a new launch configuration, running instances will continue
    to run as long as the maximum price for those running instances is higher than the current Spot price."""

    iam_instance_profile: Optional[str] = Field(default=UNSET, alias="IamInstanceProfile")
    """The name or the Amazon Resource Name (ARN) of the instance profile associated with the IAM role for the instance.
    The instance profile contains the IAM role. For more information, see IAM role for applications that run on Amazon
    EC2 instances in the Amazon EC2 Auto Scaling User Guide."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Specifies whether the launch configuration is optimized for EBS I/O (true) or not (false). The optimization
    provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal I/O performance.
    This optimization is not available with all instance types. Additional fees are incurred when you enable EBS
    optimization for an instance type that is not EBS-optimized by default. For more information, see Amazon
    EBS-optimized instances in the Amazon EC2 User Guide. The default value is false."""

    associate_public_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociatePublicIpAddress")
    """Specifies whether to assign a public IPv4 address to the group's instances. If the instance is launched into a
    default subnet, the default is to assign a public IPv4 address, unless you disabled the option to assign a public
    IPv4 address on the subnet. If the instance is launched into a nondefault subnet, the default is not to assign a
    public IPv4 address, unless you enabled the option to assign a public IPv4 address on the subnet. If you specify
    true, each instance in the Auto Scaling group receives a unique public IPv4 address. For more information, see
    Provide network connectivity for your"""

    placement_tenancy: Optional[str] = Field(default=UNSET, alias="PlacementTenancy")
    """The tenancy of the instance, either default or dedicated. An instance with dedicated tenancy runs on isolated,
    single-tenant hardware and can only be launched into a VPC. To launch dedicated instances into a shared tenancy VPC
    (a VPC with the instance placement tenancy attribute set to default), you must set the value of this property to
    dedicated. If you specify PlacementTenancy, you must specify at least one subnet for VPCZoneIdentifier when you
    create your group. Valid values: default | dedicated"""

    metadata_options: Optional[InstanceMetadataOptions] = Field(default=UNSET, alias="MetadataOptions")


class ActionCreateLaunchConfigurationRequestDict(TypedDict):
    action: Literal["CreateLaunchConfiguration"]
    version: Literal["2011-01-01"]
    launch_configuration_name: str
    image_id: NotRequired[str]
    key_name: NotRequired[str]
    security_groups: NotRequired[list[str]]
    classic_link_vpc_id: NotRequired[str]
    classic_link_vpc_security_groups: NotRequired[list[str]]
    user_data: NotRequired[str]
    instance_id: NotRequired[str]
    instance_type: NotRequired[str]
    kernel_id: NotRequired[str]
    ramdisk_id: NotRequired[str]
    block_device_mappings: NotRequired[list[BlockDeviceMappingDict]]
    instance_monitoring: NotRequired[InstanceMonitoringDict]
    spot_price: NotRequired[str]
    iam_instance_profile: NotRequired[str]
    ebs_optimized: NotRequired[bool]
    associate_public_ip_address: NotRequired[bool]
    placement_tenancy: NotRequired[str]
    metadata_options: NotRequired[InstanceMetadataOptionsDict]
