from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLifecycleHookErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLifecycleHookError:
    def map(self, status_code: int, content: bytes) -> DeleteLifecycleHookErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_lifecycle_hook_error_mapper: Final[ErrorMapper[DeleteLifecycleHookErrorBody]] = _DeleteLifecycleHookError()
