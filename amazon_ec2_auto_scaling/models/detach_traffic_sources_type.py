from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .traffic_source_identifier import TrafficSourceIdentifier, TrafficSourceIdentifierDict


class DetachTrafficSourcesType(SdkBaseModel):
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    traffic_sources: list[TrafficSourceIdentifier] = Field(alias="TrafficSources")
    """The unique identifiers of one or more traffic sources. You can specify up to 10 traffic sources."""


class DetachTrafficSourcesTypeDict(TypedDict):
    auto_scaling_group_name: str
    traffic_sources: list[TrafficSourceIdentifierDict]
