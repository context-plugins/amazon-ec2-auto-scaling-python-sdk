from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Operator(SdkBaseModel):
    principal: str = Field(alias="Principal")
    """The service principal that is authorized to manage the Auto Scaling group. When an operator is specified, only
    the designated operator service principal can make mutating changes to the Auto Scaling group."""


class OperatorDict(TypedDict):
    principal: str
