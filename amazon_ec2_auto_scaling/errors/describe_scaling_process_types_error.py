from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeScalingProcessTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeScalingProcessTypesError:
    def map(self, status_code: int, content: bytes) -> DescribeScalingProcessTypesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_scaling_process_types_error_mapper: Final[
    ErrorMapper[DescribeScalingProcessTypesErrorBody]
] = _DescribeScalingProcessTypesError()
