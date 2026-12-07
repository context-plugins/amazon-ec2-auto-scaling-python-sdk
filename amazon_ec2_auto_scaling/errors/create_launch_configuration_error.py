from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLaunchConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLaunchConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateLaunchConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_launch_configuration_error_mapper: Final[
    ErrorMapper[CreateLaunchConfigurationErrorBody]
] = _CreateLaunchConfigurationError()
