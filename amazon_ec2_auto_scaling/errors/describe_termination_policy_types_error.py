from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTerminationPolicyTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTerminationPolicyTypesError:
    def map(self, status_code: int, content: bytes) -> DescribeTerminationPolicyTypesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_termination_policy_types_error_mapper: Final[
    ErrorMapper[DescribeTerminationPolicyTypesErrorBody]
] = _DescribeTerminationPolicyTypesError()
