from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm import Alarm, AlarmDict


class PolicyArnType(SdkBaseModel):
    policy_arn: Optional[str] = Field(default=UNSET, alias="PolicyARN")
    """The Amazon Resource Name (ARN) of the policy."""

    alarms: Optional[list[Alarm]] = Field(default=UNSET, alias="Alarms")
    """The CloudWatch alarms created for the target tracking scaling policy."""


class PolicyArnTypeDict(TypedDict):
    policy_arn: NotRequired[str]
    alarms: NotRequired[list[AlarmDict]]
