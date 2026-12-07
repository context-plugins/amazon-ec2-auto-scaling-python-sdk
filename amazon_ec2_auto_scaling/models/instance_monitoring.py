from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceMonitoring(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """If true, detailed monitoring is enabled. Otherwise, basic monitoring is enabled."""


class InstanceMonitoringDict(TypedDict):
    enabled: NotRequired[bool]
