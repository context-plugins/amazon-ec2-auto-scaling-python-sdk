from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetScalingPlanResourceForecastDataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetScalingPlanResourceForecastDataError:
    def map(self, status_code: int, content: bytes) -> GetScalingPlanResourceForecastDataErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_scaling_plan_resource_forecast_data_error_mapper: Final[
    ErrorMapper[GetScalingPlanResourceForecastDataErrorBody]
] = _GetScalingPlanResourceForecastDataError()
