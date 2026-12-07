from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLifecycleHookTypesAnswer(SdkBaseModel):
    lifecycle_hook_types: Optional[list[str]] = Field(default=UNSET, alias="LifecycleHookTypes")
    """The lifecycle hook types."""


class DescribeLifecycleHookTypesAnswerDict(TypedDict):
    lifecycle_hook_types: NotRequired[list[str]]
