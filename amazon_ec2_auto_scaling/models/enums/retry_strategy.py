from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RetryStrategy(str, Enum):
    """Specifies whether to retry asynchronously if the synchronous launch fails. Valid values are NONE (default, no
    async retry) and RETRY_WITH_GROUP_CONFIGURATION (increase desired capacity and retry with group configuration)."""

    RETRY_WITH_GROUP_CONFIGURATION = "retry-with-group-configuration"
    NONE = "none"

    __str__ = str.__str__


RetryStrategyOrStr: TypeAlias = Annotated[RetryStrategy | str, open_enum_validator(RetryStrategy)]
