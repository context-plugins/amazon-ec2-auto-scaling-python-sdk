from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SuspendProcessesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SuspendProcessesError:
    def map(self, status_code: int, content: bytes) -> SuspendProcessesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


suspend_processes_error_mapper: Final[ErrorMapper[SuspendProcessesErrorBody]] = _SuspendProcessesError()
