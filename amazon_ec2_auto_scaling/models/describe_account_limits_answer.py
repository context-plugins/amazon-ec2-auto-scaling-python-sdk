from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeAccountLimitsAnswer(SdkBaseModel):
    max_number_of_auto_scaling_groups: Optional[int] = Field(default=UNSET, alias="MaxNumberOfAutoScalingGroups")
    """The maximum number of groups allowed for your account. The default is 200 groups per Region."""

    max_number_of_launch_configurations: Optional[int] = Field(default=UNSET, alias="MaxNumberOfLaunchConfigurations")
    """The maximum number of launch configurations allowed for your account. The default is 200 launch configurations
    per Region."""

    number_of_auto_scaling_groups: Optional[int] = Field(default=UNSET, alias="NumberOfAutoScalingGroups")
    """The current number of groups for your account."""

    number_of_launch_configurations: Optional[int] = Field(default=UNSET, alias="NumberOfLaunchConfigurations")
    """The current number of launch configurations for your account."""


class DescribeAccountLimitsAnswerDict(TypedDict):
    max_number_of_auto_scaling_groups: NotRequired[int]
    max_number_of_launch_configurations: NotRequired[int]
    number_of_auto_scaling_groups: NotRequired[int]
    number_of_launch_configurations: NotRequired[int]
