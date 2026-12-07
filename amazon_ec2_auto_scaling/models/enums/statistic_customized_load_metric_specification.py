from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticCustomizedLoadMetricSpecification(str, Enum):
    """The statistic of the metric. The only valid value is Sum."""

    AVERAGE = "Average"
    MINIMUM = "Minimum"
    MAXIMUM = "Maximum"
    SAMPLE_COUNT = "SampleCount"
    SUM = "Sum"

    __str__ = str.__str__


StatisticCustomizedLoadMetricSpecificationOrStr: TypeAlias = Annotated[
    StatisticCustomizedLoadMetricSpecification | str, open_enum_validator(StatisticCustomizedLoadMetricSpecification)
]
