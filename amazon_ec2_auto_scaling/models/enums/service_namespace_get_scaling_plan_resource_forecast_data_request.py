from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceNamespaceGetScalingPlanResourceForecastDataRequest(str, Enum):
    """The namespace of the AWS service. The only valid value is autoscaling."""

    AUTOSCALING = "autoscaling"
    ECS = "ecs"
    EC2 = "ec2"
    RDS = "rds"
    DYNAMODB = "dynamodb"

    __str__ = str.__str__


ServiceNamespaceGetScalingPlanResourceForecastDataRequestOrStr: TypeAlias = Annotated[
    ServiceNamespaceGetScalingPlanResourceForecastDataRequest | str,
    open_enum_validator(ServiceNamespaceGetScalingPlanResourceForecastDataRequest),
]
