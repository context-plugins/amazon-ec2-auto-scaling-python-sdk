from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AccountSetting(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the account setting. Each account setting has a unique name that identifies the specific feature it
    controls."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The current value of the account setting."""

    enforcement_type: Optional[str] = Field(default=UNSET, alias="EnforcementType")
    """The type of enforcement for the account setting. Valid values include: hard (the setting has a hard enforcement
    date after which the setting will be enforced and cannot be modified), flexible (the setting has a flexible
    enforcement where you can always modify the setting value), and none (the setting has no enforcement and can always
    be modified)."""

    enforcement_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EnforcementDate")
    """The date when the account setting will be enforced. After this date, for settings with hard enforcement type, you
    can no longer modify the setting value. This parameter is only returned for settings with hard or flexible
    enforcement types."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """The default value of the account setting before the enforcement date. Valid values are enabled and disabled. This
    parameter is only returned for settings with hard or flexible enforcement types."""

    enforced_value: Optional[str] = Field(default=UNSET, alias="EnforcedValue")
    """The value that will be enforced after the enforcement date. Valid values are enabled and disabled. This parameter
    is only returned for settings with hard or flexible enforcement types."""


class AccountSettingDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
    enforcement_type: NotRequired[str]
    enforcement_date: NotRequired[RFC3339DateTime]
    default_value: NotRequired[str]
    enforced_value: NotRequired[str]
