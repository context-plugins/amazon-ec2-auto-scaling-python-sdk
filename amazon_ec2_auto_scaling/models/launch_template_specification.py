from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateSpecification(SdkBaseModel):
    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """The ID of the launch template. To get the template ID, use the Amazon EC2 DescribeLaunchTemplates API operation.
    New launch templates can be created using the Amazon EC2 CreateLaunchTemplate API. Conditional: You must specify
    either a LaunchTemplateId or a LaunchTemplateName."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """The name of the launch template. To get the template name, use the Amazon EC2 DescribeLaunchTemplates API
    operation. New launch templates can be created using the Amazon EC2 CreateLaunchTemplate API. Conditional: You must
    specify either a LaunchTemplateId or a LaunchTemplateName."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version number, $Latest, or $Default. To get the version number, use the Amazon EC2
    DescribeLaunchTemplateVersions API operation. New launch template versions can be created using the Amazon EC2
    CreateLaunchTemplateVersion API. If the value is $Latest, Amazon EC2 Auto Scaling selects the latest version of the
    launch template when launching instances. If the value is $Default, Amazon EC2 Auto Scaling selects the default
    version of the launch template when launching instances. The default value is $Default."""


class LaunchTemplateSpecificationDict(TypedDict):
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    version: NotRequired[str]
