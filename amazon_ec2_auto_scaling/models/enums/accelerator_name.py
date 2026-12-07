from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AcceleratorName(str, Enum):
    A100 = "a100"
    V100 = "v100"
    K80 = "k80"
    T4 = "t4"
    M60 = "m60"
    RADEON_PRO_V520 = "radeon-pro-v520"
    VU9P = "vu9p"

    __str__ = str.__str__


AcceleratorNameOrStr: TypeAlias = Annotated[AcceleratorName | str, open_enum_validator(AcceleratorName)]
