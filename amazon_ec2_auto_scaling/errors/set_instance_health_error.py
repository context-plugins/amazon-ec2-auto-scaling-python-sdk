from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetInstanceHealthErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetInstanceHealthError:
    def map(self, status_code: int, content: bytes) -> SetInstanceHealthErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_instance_health_error_mapper: Final[ErrorMapper[SetInstanceHealthErrorBody]] = _SetInstanceHealthError()
