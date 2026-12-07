from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Strategy(str, Enum):
    """The strategy to use for the instance refresh. This determines how instances in the Auto Scaling group are
    updated. Default is Rolling. Rolling – Terminates instances and launches replacements in batches ReplaceRootVolume –
    Updates instances by replacing only the root volume without terminating the instance"""

    ROLLING = "Rolling"
    REPLACE_ROOT_VOLUME = "ReplaceRootVolume"

    __str__ = str.__str__


StrategyOrStr: TypeAlias = Annotated[Strategy | str, open_enum_validator(Strategy)]
