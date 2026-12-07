from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMetricCollectionTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMetricCollectionTypesError:
    def map(self, status_code: int, content: bytes) -> DescribeMetricCollectionTypesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_metric_collection_types_error_mapper: Final[
    ErrorMapper[DescribeMetricCollectionTypesErrorBody]
] = _DescribeMetricCollectionTypesError()
