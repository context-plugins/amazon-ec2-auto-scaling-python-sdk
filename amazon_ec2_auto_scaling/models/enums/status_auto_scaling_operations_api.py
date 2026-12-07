from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAutoScalingOperationsApi(str, Enum):
    """The current status for the instance refresh operation: Pending - The request was created, but the instance
    refresh has not started. InProgress - An instance refresh is in progress. Successful - An instance refresh completed
    successfully. Failed - An instance refresh failed to complete. You can troubleshoot using the status reason and the
    scaling activities. Cancelling - An ongoing instance refresh is being cancelled. Cancelled - The instance refresh is
    cancelled. RollbackInProgress - An instance refresh is being rolled back. RollbackFailed - The rollback failed to
    complete. You can troubleshoo"""

    PENDING = "Pending"
    IN_PROGRESS = "InProgress"
    SUCCESSFUL = "Successful"
    FAILED = "Failed"
    CANCELLING = "Cancelling"
    CANCELLED = "Cancelled"
    ROLLBACK_IN_PROGRESS = "RollbackInProgress"
    ROLLBACK_FAILED = "RollbackFailed"
    ROLLBACK_SUCCESSFUL = "RollbackSuccessful"
    BAKING = "Baking"

    __str__ = str.__str__


StatusAutoScalingOperationsApiOrStr: TypeAlias = Annotated[
    StatusAutoScalingOperationsApi | str, open_enum_validator(StatusAutoScalingOperationsApi)
]
