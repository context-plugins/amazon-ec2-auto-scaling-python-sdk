from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLoadBalancerTargetGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLoadBalancerTargetGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeLoadBalancerTargetGroupsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_load_balancer_target_groups_error_mapper: Final[
    ErrorMapper[DescribeLoadBalancerTargetGroupsErrorBody]
] = _DescribeLoadBalancerTargetGroupsError()
