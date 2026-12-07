from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instances_distribution import InstancesDistribution, InstancesDistributionDict
from .launch_template import LaunchTemplate, LaunchTemplateDict


class MixedInstancesPolicy(SdkBaseModel):
    launch_template: Optional[LaunchTemplate] = Field(default=UNSET, alias="LaunchTemplate")
    instances_distribution: Optional[InstancesDistribution] = Field(default=UNSET, alias="InstancesDistribution")


class MixedInstancesPolicyDict(TypedDict):
    launch_template: NotRequired[LaunchTemplateDict]
    instances_distribution: NotRequired[InstancesDistributionDict]
