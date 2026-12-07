from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceReusePolicy(SdkBaseModel):
    reuse_on_scale_in: Optional[bool] = Field(default=UNSET, alias="ReuseOnScaleIn")
    """Specifies whether instances in the Auto Scaling group can be returned to the warm pool on scale in."""


class InstanceReusePolicyDict(TypedDict):
    reuse_on_scale_in: NotRequired[bool]
