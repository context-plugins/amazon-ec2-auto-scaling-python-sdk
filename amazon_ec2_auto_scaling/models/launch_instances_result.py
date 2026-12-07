from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_collection import InstanceCollection, InstanceCollectionDict
from .launch_instances_error import LaunchInstancesError, LaunchInstancesErrorDict


class LaunchInstancesResult(SdkBaseModel):
    auto_scaling_group_name: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupName")
    """The name of the Auto Scaling group where the instances were launched."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The idempotency token used for the request, either customer-specified or auto-generated."""

    instances: Optional[list[InstanceCollection]] = Field(default=UNSET, alias="Instances")
    """A list of successfully launched instances including details such as instance type, Availability Zone, subnet,
    lifecycle state, and instance IDs."""

    errors: Optional[list[LaunchInstancesError]] = Field(default=UNSET, alias="Errors")
    """A list of errors encountered during the launch attempt including details about failed instance launches with
    their corresponding error codes and messages."""


class LaunchInstancesResultDict(TypedDict):
    auto_scaling_group_name: NotRequired[str]
    client_token: NotRequired[str]
    instances: NotRequired[list[InstanceCollectionDict]]
    errors: NotRequired[list[LaunchInstancesErrorDict]]
