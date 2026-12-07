from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs import Ebs, EbsDict


class BlockDeviceMapping(SdkBaseModel):
    virtual_name: Optional[str] = Field(default=UNSET, alias="VirtualName")
    """The name of the instance store volume (virtual device) to attach to an instance at launch. The name must be in
    the form ephemeralX where X is a number starting from zero (0), for example, ephemeral0."""

    device_name: str = Field(alias="DeviceName")
    """The device name assigned to the volume (for example, /dev/sdh or xvdh). For more information, see Device naming
    on Linux instances in the Amazon EC2 User Guide. To define a block device mapping, set the device name and exactly
    one of the following properties: Ebs, NoDevice, or VirtualName."""

    ebs: Optional[Ebs] = Field(default=UNSET, alias="Ebs")
    no_device: Optional[bool] = Field(default=UNSET, alias="NoDevice")
    """Setting this value to true prevents a volume that is included in the block device mapping of the AMI from being
    mapped to the specified device name at launch. If NoDevice is true for the root device, instances might fail the EC2
    health check. In that case, Amazon EC2 Auto Scaling launches replacement instances."""


class BlockDeviceMappingDict(TypedDict):
    virtual_name: NotRequired[str]
    device_name: str
    ebs: NotRequired[EbsDict]
    no_device: NotRequired[bool]
