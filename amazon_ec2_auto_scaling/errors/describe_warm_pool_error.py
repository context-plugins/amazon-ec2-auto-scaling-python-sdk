from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeWarmPoolErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeWarmPoolError:
    def map(self, status_code: int, content: bytes) -> DescribeWarmPoolErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_warm_pool_error_mapper: Final[ErrorMapper[DescribeWarmPoolErrorBody]] = _DescribeWarmPoolError()
