from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetDesiredCapacityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetDesiredCapacityError:
    def map(self, status_code: int, content: bytes) -> SetDesiredCapacityErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_desired_capacity_error_mapper: Final[ErrorMapper[SetDesiredCapacityErrorBody]] = _SetDesiredCapacityError()
