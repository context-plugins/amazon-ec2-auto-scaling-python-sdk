from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachLoadBalancersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachLoadBalancersError:
    def map(self, status_code: int, content: bytes) -> AttachLoadBalancersErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_load_balancers_error_mapper: Final[ErrorMapper[AttachLoadBalancersErrorBody]] = _AttachLoadBalancersError()
