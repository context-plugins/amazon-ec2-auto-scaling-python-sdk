from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .process_type import ProcessType, ProcessTypeDict


class ProcessesType(SdkBaseModel):
    processes: Optional[list[ProcessType]] = Field(default=UNSET, alias="Processes")
    """The names of the process types."""


class ProcessesTypeDict(TypedDict):
    processes: NotRequired[list[ProcessTypeDict]]
