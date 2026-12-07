from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPredictiveScalingForecastErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPredictiveScalingForecastError:
    def map(self, status_code: int, content: bytes) -> GetPredictiveScalingForecastErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_predictive_scaling_forecast_error_mapper: Final[
    ErrorMapper[GetPredictiveScalingForecastErrorBody]
] = _GetPredictiveScalingForecastError()
