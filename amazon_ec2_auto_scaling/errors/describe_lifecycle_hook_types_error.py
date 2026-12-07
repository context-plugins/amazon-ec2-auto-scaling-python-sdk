from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLifecycleHookTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLifecycleHookTypesError:
    def map(self, status_code: int, content: bytes) -> DescribeLifecycleHookTypesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_lifecycle_hook_types_error_mapper: Final[
    ErrorMapper[DescribeLifecycleHookTypesErrorBody]
] = _DescribeLifecycleHookTypesError()
