from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuspendedProcess(SdkBaseModel):
    process_name: Optional[str] = Field(default=UNSET, alias="ProcessName")
    """The name of the suspended process."""

    suspension_reason: Optional[str] = Field(default=UNSET, alias="SuspensionReason")
    """The reason that the process was suspended."""


class SuspendedProcessDict(TypedDict):
    process_name: NotRequired[str]
    suspension_reason: NotRequired[str]
