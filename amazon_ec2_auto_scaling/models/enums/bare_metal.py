from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BareMetal(str, Enum):
    """Indicates whether bare metal instance types are included, excluded, or required. Default: excluded"""

    INCLUDED = "included"
    EXCLUDED = "excluded"
    REQUIRED = "required"

    __str__ = str.__str__


BareMetalOrStr: TypeAlias = Annotated[BareMetal | str, open_enum_validator(BareMetal)]
