from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCodeAutoScalingScalingPlanApi(str, Enum):
    """The status of the scaling plan. Active - The scaling plan is active. ActiveWithProblems - The scaling plan is
    active, but the scaling configuration for one or more resources could not be applied. CreationInProgress - The
    scaling plan is being created. CreationFailed - The scaling plan could not be created. DeletionInProgress - The
    scaling plan is being deleted. DeletionFailed - The scaling plan could not be deleted. UpdateInProgress - The
    scaling plan is being updated. UpdateFailed - The scaling plan could not be updated."""

    ACTIVE = "Active"
    ACTIVE_WITH_PROBLEMS = "ActiveWithProblems"
    CREATION_IN_PROGRESS = "CreationInProgress"
    CREATION_FAILED = "CreationFailed"
    DELETION_IN_PROGRESS = "DeletionInProgress"
    DELETION_FAILED = "DeletionFailed"
    UPDATE_IN_PROGRESS = "UpdateInProgress"
    UPDATE_FAILED = "UpdateFailed"

    __str__ = str.__str__


StatusCodeAutoScalingScalingPlanApiOrStr: TypeAlias = Annotated[
    StatusCodeAutoScalingScalingPlanApi | str, open_enum_validator(StatusCodeAutoScalingScalingPlanApi)
]
