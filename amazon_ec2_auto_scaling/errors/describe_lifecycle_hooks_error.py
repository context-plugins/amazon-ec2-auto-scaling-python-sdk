from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLifecycleHooksErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLifecycleHooksError:
    def map(self, status_code: int, content: bytes) -> DescribeLifecycleHooksErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_lifecycle_hooks_error_mapper: Final[
    ErrorMapper[DescribeLifecycleHooksErrorBody]
] = _DescribeLifecycleHooksError()
