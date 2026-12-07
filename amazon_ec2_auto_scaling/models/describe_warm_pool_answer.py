from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict
from .warm_pool_configuration import WarmPoolConfiguration, WarmPoolConfigurationDict


class DescribeWarmPoolAnswer(SdkBaseModel):
    warm_pool_configuration: Optional[WarmPoolConfiguration] = Field(default=UNSET, alias="WarmPoolConfiguration")
    instances: Optional[list[Instance]] = Field(default=UNSET, alias="Instances")
    """The instances that are currently in the warm pool."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """This string indicates that the response contains more items than can be returned in a single response. To receive
    additional items, specify this string for the NextToken value when requesting the next set of items. This value is
    null when there are no more items to return."""


class DescribeWarmPoolAnswerDict(TypedDict):
    warm_pool_configuration: NotRequired[WarmPoolConfigurationDict]
    instances: NotRequired[list[InstanceDict]]
    next_token: NotRequired[str]
