from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StrategyVariantEcewff(str, Enum):
    """The strategy to use for the instance refresh. The default value is Rolling."""

    ROLLING = "Rolling"
    REPLACE_ROOT_VOLUME = "ReplaceRootVolume"

    __str__ = str.__str__


StrategyVariantEcewffOrStr: TypeAlias = Annotated[
    StrategyVariantEcewff | str, open_enum_validator(StrategyVariantEcewff)
]
