from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.pool_state import PoolStateOrStr
from .enums.status import StatusOrStr
from .instance_reuse_policy import InstanceReusePolicy, InstanceReusePolicyDict


class WarmPoolConfiguration(SdkBaseModel):
    max_group_prepared_capacity: Optional[int] = Field(default=UNSET, alias="MaxGroupPreparedCapacity")
    """The maximum number of instances that are allowed to be in the warm pool or in any state except Terminated for the
    Auto Scaling group."""

    min_size: Optional[int] = Field(default=UNSET, alias="MinSize")
    """The minimum number of instances to maintain in the warm pool."""

    pool_state: Optional[PoolStateOrStr] = Field(default=UNSET, alias="PoolState")
    """The instance state to transition to after the lifecycle actions are complete."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The status of a warm pool that is marked for deletion."""

    instance_reuse_policy: Optional[InstanceReusePolicy] = Field(default=UNSET, alias="InstanceReusePolicy")


class WarmPoolConfigurationDict(TypedDict):
    max_group_prepared_capacity: NotRequired[int]
    min_size: NotRequired[int]
    pool_state: NotRequired[PoolStateOrStr]
    status: NotRequired[StatusOrStr]
    instance_reuse_policy: NotRequired[InstanceReusePolicyDict]
