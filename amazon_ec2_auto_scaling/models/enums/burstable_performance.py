from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BurstablePerformance(str, Enum):
    """Indicates whether burstable performance instance types are included, excluded, or required. For more information,
    see Burstable performance instances in the Amazon EC2 User Guide. Default: excluded"""

    INCLUDED = "included"
    EXCLUDED = "excluded"
    REQUIRED = "required"

    __str__ = str.__str__


BurstablePerformanceOrStr: TypeAlias = Annotated[BurstablePerformance | str, open_enum_validator(BurstablePerformance)]
