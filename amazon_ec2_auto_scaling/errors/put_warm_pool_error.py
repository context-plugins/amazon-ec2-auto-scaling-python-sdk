from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutWarmPoolErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutWarmPoolError:
    def map(self, status_code: int, content: bytes) -> PutWarmPoolErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_warm_pool_error_mapper: Final[ErrorMapper[PutWarmPoolErrorBody]] = _PutWarmPoolError()
