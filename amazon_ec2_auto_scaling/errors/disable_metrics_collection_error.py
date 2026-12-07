from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableMetricsCollectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableMetricsCollectionError:
    def map(self, status_code: int, content: bytes) -> DisableMetricsCollectionErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_metrics_collection_error_mapper: Final[
    ErrorMapper[DisableMetricsCollectionErrorBody]
] = _DisableMetricsCollectionError()
