from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteWarmPoolErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteWarmPoolError:
    def map(self, status_code: int, content: bytes) -> DeleteWarmPoolErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_warm_pool_error_mapper: Final[ErrorMapper[DeleteWarmPoolErrorBody]] = _DeleteWarmPoolError()
