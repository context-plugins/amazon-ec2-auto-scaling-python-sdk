from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteScalingPlanErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteScalingPlanError:
    def map(self, status_code: int, content: bytes) -> DeleteScalingPlanErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_scaling_plan_error_mapper: Final[ErrorMapper[DeleteScalingPlanErrorBody]] = _DeleteScalingPlanError()
