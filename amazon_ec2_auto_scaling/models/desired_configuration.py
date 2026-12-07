from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template_specification import LaunchTemplateSpecification, LaunchTemplateSpecificationDict
from .mixed_instances_policy import MixedInstancesPolicy, MixedInstancesPolicyDict


class DesiredConfiguration(SdkBaseModel):
    launch_template: Optional[LaunchTemplateSpecification] = Field(default=UNSET, alias="LaunchTemplate")
    mixed_instances_policy: Optional[MixedInstancesPolicy] = Field(default=UNSET, alias="MixedInstancesPolicy")


class DesiredConfigurationDict(TypedDict):
    launch_template: NotRequired[LaunchTemplateSpecificationDict]
    mixed_instances_policy: NotRequired[MixedInstancesPolicyDict]
