from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachLoadBalancersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachLoadBalancersError:
    def map(self, status_code: int, content: bytes) -> DetachLoadBalancersErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_load_balancers_error_mapper: Final[ErrorMapper[DetachLoadBalancersErrorBody]] = _DetachLoadBalancersError()
