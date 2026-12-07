from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachInstancesError:
    def map(self, status_code: int, content: bytes) -> AttachInstancesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_instances_error_mapper: Final[ErrorMapper[AttachInstancesErrorBody]] = _AttachInstancesError()
