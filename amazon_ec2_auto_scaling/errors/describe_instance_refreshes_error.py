from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeInstanceRefreshesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeInstanceRefreshesError:
    def map(self, status_code: int, content: bytes) -> DescribeInstanceRefreshesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_instance_refreshes_error_mapper: Final[
    ErrorMapper[DescribeInstanceRefreshesErrorBody]
] = _DescribeInstanceRefreshesError()
