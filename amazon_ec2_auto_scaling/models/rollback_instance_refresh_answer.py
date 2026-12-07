from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RollbackInstanceRefreshAnswer(SdkBaseModel):
    instance_refresh_id: Optional[str] = Field(default=UNSET, alias="InstanceRefreshId")
    """The instance refresh ID associated with the request. This is the unique ID assigned to the instance refresh when
    it was started."""


class RollbackInstanceRefreshAnswerDict(TypedDict):
    instance_refresh_id: NotRequired[str]
