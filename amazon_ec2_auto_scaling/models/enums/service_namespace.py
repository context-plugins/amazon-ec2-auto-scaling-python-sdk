from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceNamespace(str, Enum):
    """The namespace of the AWS service."""

    AUTOSCALING = "autoscaling"
    ECS = "ecs"
    EC2 = "ec2"
    RDS = "rds"
    DYNAMODB = "dynamodb"

    __str__ = str.__str__


ServiceNamespaceOrStr: TypeAlias = Annotated[ServiceNamespace | str, open_enum_validator(ServiceNamespace)]
