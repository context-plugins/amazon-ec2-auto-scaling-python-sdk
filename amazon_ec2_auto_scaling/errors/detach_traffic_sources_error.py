from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachTrafficSourcesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachTrafficSourcesError:
    def map(self, status_code: int, content: bytes) -> DetachTrafficSourcesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_traffic_sources_error_mapper: Final[ErrorMapper[DetachTrafficSourcesErrorBody]] = _DetachTrafficSourcesError()
