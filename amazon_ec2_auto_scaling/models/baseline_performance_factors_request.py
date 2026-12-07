from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cpu_performance_factor_request import CpuPerformanceFactorRequest, CpuPerformanceFactorRequestDict


class BaselinePerformanceFactorsRequest(SdkBaseModel):
    cpu: Optional[CpuPerformanceFactorRequest] = Field(default=UNSET, alias="Cpu")


class BaselinePerformanceFactorsRequestDict(TypedDict):
    cpu: NotRequired[CpuPerformanceFactorRequestDict]
