from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartInstanceRefreshAnswer(SdkBaseModel):
    instance_refresh_id: Optional[str] = Field(default=UNSET, alias="InstanceRefreshId")
    """A unique ID for tracking the progress of the instance refresh."""


class StartInstanceRefreshAnswerDict(TypedDict):
    instance_refresh_id: NotRequired[str]
