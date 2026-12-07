from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template_overrides import LaunchTemplateOverrides, LaunchTemplateOverridesDict
from .launch_template_specification import LaunchTemplateSpecification, LaunchTemplateSpecificationDict


class LaunchTemplate(SdkBaseModel):
    launch_template_specification: Optional[LaunchTemplateSpecification] = Field(
        default=UNSET, alias="LaunchTemplateSpecification"
    )
    overrides: Optional[list[LaunchTemplateOverrides]] = Field(default=UNSET, alias="Overrides")
    """Any properties that you specify override the same properties in the launch template."""


class LaunchTemplateDict(TypedDict):
    launch_template_specification: NotRequired[LaunchTemplateSpecificationDict]
    overrides: NotRequired[list[LaunchTemplateOverridesDict]]
