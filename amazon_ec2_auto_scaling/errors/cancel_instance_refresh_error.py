from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelInstanceRefreshErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelInstanceRefreshError:
    def map(self, status_code: int, content: bytes) -> CancelInstanceRefreshErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_instance_refresh_error_mapper: Final[ErrorMapper[CancelInstanceRefreshErrorBody]] = _CancelInstanceRefreshError()
