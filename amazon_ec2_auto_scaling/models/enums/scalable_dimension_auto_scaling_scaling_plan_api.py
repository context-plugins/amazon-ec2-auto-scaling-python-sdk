from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScalableDimensionAutoScalingScalingPlanApi(str, Enum):
    """The scalable dimension associated with the resource. autoscaling:autoScalingGroup:DesiredCapacity - The desired
    capacity of an Auto Scaling group. ecs:service:DesiredCount - The desired task count of an ECS service.
    ec2:spot-fleet-request:TargetCapacity - The target capacity of a Spot Fleet request.
    dynamodb:table:ReadCapacityUnits - The provisioned read capacity for a DynamoDB table.
    dynamodb:table:WriteCapacityUnits - The provisioned write capacity for a DynamoDB table.
    dynamodb:index:ReadCapacityUnits - The provisioned read capacity for a DynamoDB global secondary index.
    dynamodb:index:Writ"""

    AUTOSCALING_AUTO_SCALING_GROUP_DESIRED_CAPACITY = "autoscaling:autoScalingGroup:DesiredCapacity"
    ECS_SERVICE_DESIRED_COUNT = "ecs:service:DesiredCount"
    EC2_SPOT_FLEET_REQUEST_TARGET_CAPACITY = "ec2:spot-fleet-request:TargetCapacity"
    RDS_CLUSTER_READ_REPLICA_COUNT = "rds:cluster:ReadReplicaCount"
    DYNAMODB_TABLE_READ_CAPACITY_UNITS = "dynamodb:table:ReadCapacityUnits"
    DYNAMODB_TABLE_WRITE_CAPACITY_UNITS = "dynamodb:table:WriteCapacityUnits"
    DYNAMODB_INDEX_READ_CAPACITY_UNITS = "dynamodb:index:ReadCapacityUnits"
    DYNAMODB_INDEX_WRITE_CAPACITY_UNITS = "dynamodb:index:WriteCapacityUnits"

    __str__ = str.__str__


ScalableDimensionAutoScalingScalingPlanApiOrStr: TypeAlias = Annotated[
    ScalableDimensionAutoScalingScalingPlanApi | str, open_enum_validator(ScalableDimensionAutoScalingScalingPlanApi)
]
