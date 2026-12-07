from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLaunchConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLaunchConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteLaunchConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_launch_configuration_error_mapper: Final[
    ErrorMapper[DeleteLaunchConfigurationErrorBody]
] = _DeleteLaunchConfigurationError()
