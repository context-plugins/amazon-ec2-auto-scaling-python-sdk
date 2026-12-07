from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCode(str, Enum):
    """The current status of the activity."""

    PENDING_SPOT_BID_PLACEMENT = "PendingSpotBidPlacement"
    WAITING_FOR_SPOT_INSTANCE_REQUEST_ID = "WaitingForSpotInstanceRequestId"
    WAITING_FOR_SPOT_INSTANCE_ID = "WaitingForSpotInstanceId"
    WAITING_FOR_INSTANCE_ID = "WaitingForInstanceId"
    PRE_IN_SERVICE = "PreInService"
    IN_PROGRESS = "InProgress"
    WAITING_FOR_ELB_CONNECTION_DRAINING = "WaitingForELBConnectionDraining"
    MID_LIFECYCLE_ACTION = "MidLifecycleAction"
    WAITING_FOR_INSTANCE_WARMUP = "WaitingForInstanceWarmup"
    SUCCESSFUL = "Successful"
    FAILED = "Failed"
    CANCELLED = "Cancelled"
    WAITING_FOR_CONNECTION_DRAINING = "WaitingForConnectionDraining"
    WAITING_FOR_IN_PLACE_UPDATE_TO_START = "WaitingForInPlaceUpdateToStart"
    WAITING_FOR_IN_PLACE_UPDATE_TO_FINALIZE = "WaitingForInPlaceUpdateToFinalize"
    IN_PLACE_UPDATE_IN_PROGRESS = "InPlaceUpdateInProgress"

    __str__ = str.__str__


StatusCodeOrStr: TypeAlias = Annotated[StatusCode | str, open_enum_validator(StatusCode)]
