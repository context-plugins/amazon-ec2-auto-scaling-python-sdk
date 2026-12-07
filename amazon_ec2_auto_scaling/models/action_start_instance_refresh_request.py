from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .desired_configuration import DesiredConfiguration, DesiredConfigurationDict
from .enums.strategy_variant_ecewff import StrategyVariantEcewffOrStr
from .refresh_preferences import RefreshPreferences, RefreshPreferencesDict


class ActionStartInstanceRefreshRequest(SdkBaseModel):
    action: Literal["StartInstanceRefresh"] = Field(default="StartInstanceRefresh", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    strategy: Optional[StrategyVariantEcewffOrStr] = Field(default=UNSET, alias="Strategy")
    """The strategy to use for the instance refresh. The default value is Rolling."""

    desired_configuration: Optional[DesiredConfiguration] = Field(default=UNSET, alias="DesiredConfiguration")
    preferences: Optional[RefreshPreferences] = Field(default=UNSET, alias="Preferences")


class ActionStartInstanceRefreshRequestDict(TypedDict):
    action: Literal["StartInstanceRefresh"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    strategy: NotRequired[StrategyVariantEcewffOrStr]
    desired_configuration: NotRequired[DesiredConfigurationDict]
    preferences: NotRequired[RefreshPreferencesDict]
