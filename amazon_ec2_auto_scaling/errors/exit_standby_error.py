from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ExitStandbyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ExitStandbyError:
    def map(self, status_code: int, content: bytes) -> ExitStandbyErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


exit_standby_error_mapper: Final[ErrorMapper[ExitStandbyErrorBody]] = _ExitStandbyError()
