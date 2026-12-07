from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResumeProcessesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResumeProcessesError:
    def map(self, status_code: int, content: bytes) -> ResumeProcessesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


resume_processes_error_mapper: Final[ErrorMapper[ResumeProcessesErrorBody]] = _ResumeProcessesError()
