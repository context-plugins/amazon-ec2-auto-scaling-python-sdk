from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .traffic_source_identifier import TrafficSourceIdentifier, TrafficSourceIdentifierDict


class ActionDetachTrafficSourcesRequest(SdkBaseModel):
    action: Literal["DetachTrafficSources"] = Field(default="DetachTrafficSources", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    traffic_sources: list[TrafficSourceIdentifier] = Field(alias="TrafficSources")
    """The unique identifiers of one or more traffic sources. You can specify up to 10 traffic sources."""


class ActionDetachTrafficSourcesRequestDict(TypedDict):
    action: Literal["DetachTrafficSources"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    traffic_sources: list[TrafficSourceIdentifierDict]
