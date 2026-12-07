from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachLoadBalancerTargetGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachLoadBalancerTargetGroupsError:
    def map(self, status_code: int, content: bytes) -> DetachLoadBalancerTargetGroupsErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_load_balancer_target_groups_error_mapper: Final[
    ErrorMapper[DetachLoadBalancerTargetGroupsErrorBody]
] = _DetachLoadBalancerTargetGroupsError()
