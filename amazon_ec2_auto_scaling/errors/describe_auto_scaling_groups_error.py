from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAutoScalingGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAutoScalingGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeAutoScalingGroupsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_auto_scaling_groups_error_mapper: Final[
    ErrorMapper[DescribeAutoScalingGroupsErrorBody]
] = _DescribeAutoScalingGroupsError()
