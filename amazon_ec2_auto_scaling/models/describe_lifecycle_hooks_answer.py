from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_hook import LifecycleHook, LifecycleHookDict


class DescribeLifecycleHooksAnswer(SdkBaseModel):
    lifecycle_hooks: Optional[list[LifecycleHook]] = Field(default=UNSET, alias="LifecycleHooks")
    """The lifecycle hooks for the specified group."""


class DescribeLifecycleHooksAnswerDict(TypedDict):
    lifecycle_hooks: NotRequired[list[LifecycleHookDict]]
