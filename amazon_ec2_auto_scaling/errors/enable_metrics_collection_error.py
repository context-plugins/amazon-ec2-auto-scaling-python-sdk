from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableMetricsCollectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableMetricsCollectionError:
    def map(self, status_code: int, content: bytes) -> EnableMetricsCollectionErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_metrics_collection_error_mapper: Final[
    ErrorMapper[EnableMetricsCollectionErrorBody]
] = _EnableMetricsCollectionError()
