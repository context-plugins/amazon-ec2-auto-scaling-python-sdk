from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .instance_metadata_options import InstanceMetadataOptions, InstanceMetadataOptionsDict
from .instance_monitoring import InstanceMonitoring, InstanceMonitoringDict


class LaunchConfiguration(SdkBaseModel):
    launch_configuration_name: str = Field(alias="LaunchConfigurationName")
    """The name of the launch configuration."""

    launch_configuration_arn: Optional[str] = Field(default=UNSET, alias="LaunchConfigurationARN")
    """The Amazon Resource Name (ARN) of the launch configuration."""

    image_id: str = Field(alias="ImageId")
    """The ID of the Amazon Machine Image (AMI) to use to launch your EC2 instances. For more information, see Find a
    Linux AMI in the Amazon EC2 User Guide."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair. For more information, see Amazon EC2 key pairs and Amazon EC2 instances in the Amazon
    EC2 User Guide."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """A list that contains the security groups to assign to the instances in the Auto Scaling group. For more
    information, see Control traffic to your Amazon Web Services resources using security groups in the Amazon Virtual
    Private Cloud User Guide."""

    classic_link_vpc_id: Optional[str] = Field(default=UNSET, alias="ClassicLinkVPCId")
    """Available for backward compatibility."""

    classic_link_vpc_security_groups: Optional[list[str]] = Field(default=UNSET, alias="ClassicLinkVPCSecurityGroups")
    """Available for backward compatibility."""

    user_data: Optional[str] = Field(default=UNSET, alias="UserData")
    """The user data to make available to the launched EC2 instances. For more information, see Instance metadata and
    user data in the Amazon EC2 User Guide. If you are using a command line tool, base64-encoding is performed for you,
    and you can load the text from a file. Otherwise, you must provide base64-encoded text. User data is limited to 16
    KB."""

    instance_type: str = Field(alias="InstanceType")
    """The instance type for the instances. For information about available instance types, see Available instance types
    in the Amazon EC2 User Guide."""

    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The ID of the kernel associated with the AMI."""

    ramdisk_id: Optional[str] = Field(default=UNSET, alias="RamdiskId")
    """The ID of the RAM disk associated with the AMI."""

    block_device_mappings: Optional[list[BlockDeviceMapping]] = Field(default=UNSET, alias="BlockDeviceMappings")
    """The block device mapping entries that define the block devices to attach to the instances at launch. By default,
    the block devices specified in the block device mapping for the AMI are used. For more information, see Block device
    mappings in the Amazon EC2 User Guide."""

    instance_monitoring: Optional[InstanceMonitoring] = Field(default=UNSET, alias="InstanceMonitoring")
    spot_price: Optional[str] = Field(default=UNSET, alias="SpotPrice")
    """The maximum hourly price to be paid for any Spot Instance launched to fulfill the request. Spot Instances are
    launched when the price you specify exceeds the current Spot price. For more information, see Requesting Spot
    Instances for fault-tolerant and flexible applications in the Amazon EC2 Auto Scaling User Guide."""

    iam_instance_profile: Optional[str] = Field(default=UNSET, alias="IamInstanceProfile")
    """The name or the Amazon Resource Name (ARN) of the instance profile associated with the IAM role for the instance.
    The instance profile contains the IAM role. For more information, see IAM role for applications that run on Amazon
    EC2 instances in the Amazon EC2 Auto Scaling User Guide."""

    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The creation date and time for the launch configuration."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Specifies whether the launch configuration is optimized for EBS I/O (true) or not (false). For more information,
    see Amazon EBS-optimized instances in the Amazon EC2 User Guide."""

    associate_public_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociatePublicIpAddress")
    """Specifies whether to assign a public IPv4 address to the group's instances. If the instance is launched into a
    default subnet, the default is to assign a public IPv4 address, unless you disabled the option to assign a public
    IPv4 address on the subnet. If the instance is launched into a nondefault subnet, the default is not to assign a
    public IPv4 address, unless you enabled the option to assign a public IPv4 address on the subnet. For more
    information, see Provide network connectivity for your Auto Scaling instances using Amazon VPC in the Amazon EC2
    Auto Scaling User Guide."""

    placement_tenancy: Optional[str] = Field(default=UNSET, alias="PlacementTenancy")
    """The tenancy of the instance, either default or dedicated. An instance with dedicated tenancy runs on isolated,
    single-tenant hardware and can only be launched into a VPC."""

    metadata_options: Optional[InstanceMetadataOptions] = Field(default=UNSET, alias="MetadataOptions")


class LaunchConfigurationDict(TypedDict):
    launch_configuration_name: str
    launch_configuration_arn: NotRequired[str]
    image_id: str
    key_name: NotRequired[str]
    security_groups: NotRequired[list[str]]
    classic_link_vpc_id: NotRequired[str]
    classic_link_vpc_security_groups: NotRequired[list[str]]
    user_data: NotRequired[str]
    instance_type: str
    kernel_id: NotRequired[str]
    ramdisk_id: NotRequired[str]
    block_device_mappings: NotRequired[list[BlockDeviceMappingDict]]
    instance_monitoring: NotRequired[InstanceMonitoringDict]
    spot_price: NotRequired[str]
    iam_instance_profile: NotRequired[str]
    created_time: RFC3339DateTime
    ebs_optimized: NotRequired[bool]
    associate_public_ip_address: NotRequired[bool]
    placement_tenancy: NotRequired[str]
    metadata_options: NotRequired[InstanceMetadataOptionsDict]
