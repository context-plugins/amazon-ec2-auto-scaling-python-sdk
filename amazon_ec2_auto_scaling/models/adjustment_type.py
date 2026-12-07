from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdjustmentType(SdkBaseModel):
    adjustment_type: Optional[str] = Field(default=UNSET, alias="AdjustmentType")
    """The policy adjustment type. The valid values are ChangeInCapacity, ExactCapacity, and PercentChangeInCapacity."""


class AdjustmentTypeDict(TypedDict):
    adjustment_type: NotRequired[str]
