from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_source_identifier import TrafficSourceIdentifier, TrafficSourceIdentifierDict


class ActionAttachTrafficSourcesRequest(SdkBaseModel):
    action: Literal["AttachTrafficSources"] = Field(default="AttachTrafficSources", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    traffic_sources: list[TrafficSourceIdentifier] = Field(alias="TrafficSources")
    """The unique identifiers of one or more traffic sources. You can specify up to 10 traffic sources."""

    skip_zonal_shift_validation: Optional[bool] = Field(default=UNSET, alias="SkipZonalShiftValidation")
    """If you enable zonal shift with cross-zone disabled load balancers, capacity could become imbalanced across
    Availability Zones. To skip the validation, specify true. For more information, see Auto Scaling group zonal shift
    in the Amazon EC2 Auto Scaling User Guide."""


class ActionAttachTrafficSourcesRequestDict(TypedDict):
    action: Literal["AttachTrafficSources"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    traffic_sources: list[TrafficSourceIdentifierDict]
    skip_zonal_shift_validation: NotRequired[bool]
