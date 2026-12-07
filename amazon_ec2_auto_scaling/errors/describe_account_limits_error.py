from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAccountLimitsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAccountLimitsError:
    def map(self, status_code: int, content: bytes) -> DescribeAccountLimitsErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_account_limits_error_mapper: Final[ErrorMapper[DescribeAccountLimitsErrorBody]] = _DescribeAccountLimitsError()
