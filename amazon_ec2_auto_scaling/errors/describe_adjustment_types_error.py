from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAdjustmentTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAdjustmentTypesError:
    def map(self, status_code: int, content: bytes) -> DescribeAdjustmentTypesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_adjustment_types_error_mapper: Final[
    ErrorMapper[DescribeAdjustmentTypesErrorBody]
] = _DescribeAdjustmentTypesError()
