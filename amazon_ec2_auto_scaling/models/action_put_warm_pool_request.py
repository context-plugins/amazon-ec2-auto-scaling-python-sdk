from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.pool_state_variant_wqrdss import PoolStateVariantWqrdssOrStr
from .instance_reuse_policy import InstanceReusePolicy, InstanceReusePolicyDict


class ActionPutWarmPoolRequest(SdkBaseModel):
    action: Literal["PutWarmPool"] = Field(default="PutWarmPool", alias="Action")
    version: Literal["2011-01-01"] = Field(default="2011-01-01", alias="Version")
    auto_scaling_group_name: str = Field(alias="AutoScalingGroupName")
    """The name of the Auto Scaling group."""

    max_group_prepared_capacity: Optional[int] = Field(default=UNSET, alias="MaxGroupPreparedCapacity")
    """Specifies the maximum number of instances that are allowed to be in the warm pool or in any state except
    Terminated for the Auto Scaling group. This is an optional property. Specify it only if you do not want the warm
    pool size to be determined by the difference between the group's maximum capacity and its desired capacity. If a
    value for MaxGroupPreparedCapacity is not specified, Amazon EC2 Auto Scaling launches and maintains the difference
    between the group's maximum capacity and its desired capacity. If you specify a value for MaxGroupPreparedCapacity,
    Amazon EC2 Auto Scaling uses the diffe"""

    min_size: Optional[int] = Field(default=UNSET, alias="MinSize")
    """Specifies the minimum number of instances to maintain in the warm pool. This helps you to ensure that there is
    always a certain number of warmed instances available to handle traffic spikes. Defaults to 0 if not specified."""

    pool_state: Optional[PoolStateVariantWqrdssOrStr] = Field(default=UNSET, alias="PoolState")
    """Sets the instance state to transition to after the lifecycle actions are complete. Default is Stopped."""

    instance_reuse_policy: Optional[InstanceReusePolicy] = Field(default=UNSET, alias="InstanceReusePolicy")


class ActionPutWarmPoolRequestDict(TypedDict):
    action: Literal["PutWarmPool"]
    version: Literal["2011-01-01"]
    auto_scaling_group_name: str
    max_group_prepared_capacity: NotRequired[int]
    min_size: NotRequired[int]
    pool_state: NotRequired[PoolStateVariantWqrdssOrStr]
    instance_reuse_policy: NotRequired[InstanceReusePolicyDict]
