from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .adjustment_type import AdjustmentType, AdjustmentTypeDict


class DescribeAdjustmentTypesAnswer(SdkBaseModel):
    adjustment_types: Optional[list[AdjustmentType]] = Field(default=UNSET, alias="AdjustmentTypes")
    """The policy adjustment types."""


class DescribeAdjustmentTypesAnswerDict(TypedDict):
    adjustment_types: NotRequired[list[AdjustmentTypeDict]]
