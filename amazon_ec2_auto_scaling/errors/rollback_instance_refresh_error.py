from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RollbackInstanceRefreshErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RollbackInstanceRefreshError:
    def map(self, status_code: int, content: bytes) -> RollbackInstanceRefreshErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


rollback_instance_refresh_error_mapper: Final[
    ErrorMapper[RollbackInstanceRefreshErrorBody]
] = _RollbackInstanceRefreshError()
