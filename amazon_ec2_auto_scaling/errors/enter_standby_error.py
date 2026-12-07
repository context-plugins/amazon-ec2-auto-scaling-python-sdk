from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnterStandbyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnterStandbyError:
    def map(self, status_code: int, content: bytes) -> EnterStandbyErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enter_standby_error_mapper: Final[ErrorMapper[EnterStandbyErrorBody]] = _EnterStandbyError()
