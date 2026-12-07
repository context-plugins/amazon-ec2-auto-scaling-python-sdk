from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LaunchConfigurationNameType(SdkBaseModel):
    launch_configuration_name: str = Field(alias="LaunchConfigurationName")
    """The name of the launch configuration."""


class LaunchConfigurationNameTypeDict(TypedDict):
    launch_configuration_name: str
