from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_capacity_type import TargetCapacityTypeOrStr


class DistributionSegment(SdkBaseModel):
    target_capacity_types: Optional[list[TargetCapacityTypeOrStr]] = Field(default=UNSET, alias="TargetCapacityTypes")
    """The capacity types to prioritize, in order. Amazon EC2 Auto Scaling attempts to launch instances in the priority
    order of the capacity types, and within each capacity type, in the order of instance types listed in your launch
    template Overrides. The following lists the valid values: on-demand-capacity-reservation On-Demand Capacity
    Reservations. capacity-block Capacity Blocks. interruptible-capacity-reservation Interruptible Capacity
    Reservations. on-demand On-Demand capacity. Include this value to allow the group to fall back to On-Demand capacity
    when the preceding capacity types are unavail"""


class DistributionSegmentDict(TypedDict):
    target_capacity_types: NotRequired[list[TargetCapacityTypeOrStr]]
