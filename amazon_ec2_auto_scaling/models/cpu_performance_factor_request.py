from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .performance_factor_reference_request import (
    PerformanceFactorReferenceRequest,
    PerformanceFactorReferenceRequestDict,
)


class CpuPerformanceFactorRequest(SdkBaseModel):
    references: Optional[list[PerformanceFactorReferenceRequest]] = Field(default=UNSET, alias="References")
    """Specify an instance family to use as the baseline reference for CPU performance. All instance types that match
    your specified attributes will be compared against the CPU performance of the referenced instance family, regardless
    of CPU manufacturer or architecture differences. Currently only one instance family can be specified in the list."""


class CpuPerformanceFactorRequestDict(TypedDict):
    references: NotRequired[list[PerformanceFactorReferenceRequestDict]]
