from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExecutePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExecutePolicyError:
    def map(self, status_code: int, content: bytes) -> ExecutePolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


execute_policy_error_mapper: Final[ErrorMapper[ExecutePolicyErrorBody]] = _ExecutePolicyError()
