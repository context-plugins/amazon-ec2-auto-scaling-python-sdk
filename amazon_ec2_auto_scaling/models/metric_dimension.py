from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MetricDimension(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the dimension."""

    value: str = Field(alias="Value")
    """The value of the dimension."""


class MetricDimensionDict(TypedDict):
    name: str
    value: str
