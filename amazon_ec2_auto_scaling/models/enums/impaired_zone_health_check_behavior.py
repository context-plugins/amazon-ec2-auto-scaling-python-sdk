from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImpairedZoneHealthCheckBehavior(str, Enum):
    """Specifies the health check behavior for the impaired Availability Zone in an active zonal shift. If you select
    Replace unhealthy, instances that appear unhealthy will be replaced in all Availability Zones. If you select Ignore
    unhealthy, instances will not be replaced in the Availability Zone with the active zonal shift. For more
    information, see Auto Scaling group zonal shift in the Amazon EC2 Auto Scaling User Guide."""

    REPLACE_UNHEALTHY = "ReplaceUnhealthy"
    IGNORE_UNHEALTHY = "IgnoreUnhealthy"

    __str__ = str.__str__


ImpairedZoneHealthCheckBehaviorOrStr: TypeAlias = Annotated[
    ImpairedZoneHealthCheckBehavior | str, open_enum_validator(ImpairedZoneHealthCheckBehavior)
]
