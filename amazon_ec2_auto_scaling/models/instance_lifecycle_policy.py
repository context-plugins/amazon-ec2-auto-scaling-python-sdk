from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retention_triggers import RetentionTriggers, RetentionTriggersDict


class InstanceLifecyclePolicy(SdkBaseModel):
    retention_triggers: Optional[RetentionTriggers] = Field(default=UNSET, alias="RetentionTriggers")


class InstanceLifecyclePolicyDict(TypedDict):
    retention_triggers: NotRequired[RetentionTriggersDict]
