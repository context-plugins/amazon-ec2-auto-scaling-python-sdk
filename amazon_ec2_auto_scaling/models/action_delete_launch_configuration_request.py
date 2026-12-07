from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteLaunchConfigurationRequest(SdkBaseModel):
    action: Literal["DeleteLaunchConfiguration"] = Field(default="DeleteLaunchConfiguration", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    launch_configuration_name: str = Field(alias="LaunchConfigurationName")
    """The name of the launch configuration."""


class ActionDeleteLaunchConfigurationRequestDict(TypedDict):
    action: Literal["DeleteLaunchConfiguration"]
    version: Literal["2011-01-01"]
    launch_configuration_name: str
