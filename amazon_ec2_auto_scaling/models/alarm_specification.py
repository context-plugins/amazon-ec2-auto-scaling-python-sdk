from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AlarmSpecification(SdkBaseModel):
    alarms: Optional[list[str]] = Field(default=UNSET, alias="Alarms")
    """The names of one or more CloudWatch alarms to monitor for the instance refresh. You can specify up to 10
    alarms."""


class AlarmSpecificationDict(TypedDict):
    alarms: NotRequired[list[str]]
