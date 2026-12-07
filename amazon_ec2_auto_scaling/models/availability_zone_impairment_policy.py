from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.impaired_zone_health_check_behavior import ImpairedZoneHealthCheckBehaviorOrStr


class AvailabilityZoneImpairmentPolicy(SdkBaseModel):
    zonal_shift_enabled: Optional[bool] = Field(default=UNSET, alias="ZonalShiftEnabled")
    """If true, enable zonal shift for your Auto Scaling group."""

    impaired_zone_health_check_behavior: Optional[ImpairedZoneHealthCheckBehaviorOrStr] = Field(
        default=UNSET, alias="ImpairedZoneHealthCheckBehavior"
    )
    """Specifies the health check behavior for the impaired Availability Zone in an active zonal shift. If you select
    Replace unhealthy, instances that appear unhealthy will be replaced in all Availability Zones. If you select Ignore
    unhealthy, instances will not be replaced in the Availability Zone with the active zonal shift. For more
    information, see Auto Scaling group zonal shift in the Amazon EC2 Auto Scaling User Guide."""


class AvailabilityZoneImpairmentPolicyDict(TypedDict):
    zonal_shift_enabled: NotRequired[bool]
    impaired_zone_health_check_behavior: NotRequired[ImpairedZoneHealthCheckBehaviorOrStr]
