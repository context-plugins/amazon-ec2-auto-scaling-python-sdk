from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_refresh_live_pool_progress import InstanceRefreshLivePoolProgress, InstanceRefreshLivePoolProgressDict
from .instance_refresh_warm_pool_progress import InstanceRefreshWarmPoolProgress, InstanceRefreshWarmPoolProgressDict


class InstanceRefreshProgressDetails(SdkBaseModel):
    live_pool_progress: Optional[InstanceRefreshLivePoolProgress] = Field(default=UNSET, alias="LivePoolProgress")
    warm_pool_progress: Optional[InstanceRefreshWarmPoolProgress] = Field(default=UNSET, alias="WarmPoolProgress")


class InstanceRefreshProgressDetailsDict(TypedDict):
    live_pool_progress: NotRequired[InstanceRefreshLivePoolProgressDict]
    warm_pool_progress: NotRequired[InstanceRefreshWarmPoolProgressDict]
