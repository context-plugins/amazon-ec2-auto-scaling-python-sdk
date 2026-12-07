from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetInstanceProtectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetInstanceProtectionError:
    def map(self, status_code: int, content: bytes) -> SetInstanceProtectionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_instance_protection_error_mapper: Final[ErrorMapper[SetInstanceProtectionErrorBody]] = _SetInstanceProtectionError()
