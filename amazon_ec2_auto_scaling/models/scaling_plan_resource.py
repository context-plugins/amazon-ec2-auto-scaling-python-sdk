from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .autoscaling_plans_scaling_policy import AutoscalingPlansScalingPolicy, AutoscalingPlansScalingPolicyDict
from .enums.scalable_dimension import ScalableDimensionOrStr
from .enums.scaling_status_code import ScalingStatusCodeOrStr
from .enums.service_namespace import ServiceNamespaceOrStr


class ScalingPlanResource(SdkBaseModel):
    scaling_plan_name: str = Field(alias="ScalingPlanName")
    """The name of the scaling plan."""

    scaling_plan_version: int = Field(alias="ScalingPlanVersion")
    """The version number of the scaling plan."""

    service_namespace: ServiceNamespaceOrStr = Field(alias="ServiceNamespace")
    """The namespace of the AWS service."""

    resource_id: str = Field(alias="ResourceId")
    """The ID of the resource. This string consists of the resource type and unique identifier. Auto Scaling group - The
    resource type is autoScalingGroup and the unique identifier is the name of the Auto Scaling group. Example:
    autoScalingGroup/my-asg. ECS service - The resource type is service and the unique identifier is the cluster name
    and service name. Example: service/default/sample-webapp. Spot Fleet request - The resource type is
    spot-fleet-request and the unique identifier is the Spot Fleet request ID. Example:
    spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE. DynamoDB table - Th"""

    scalable_dimension: ScalableDimensionOrStr = Field(alias="ScalableDimension")
    """The scalable dimension for the resource. autoscaling:autoScalingGroup:DesiredCapacity - The desired capacity of
    an Auto Scaling group. ecs:service:DesiredCount - The desired task count of an ECS service.
    ec2:spot-fleet-request:TargetCapacity - The target capacity of a Spot Fleet request.
    dynamodb:table:ReadCapacityUnits - The provisioned read capacity for a DynamoDB table.
    dynamodb:table:WriteCapacityUnits - The provisioned write capacity for a DynamoDB table.
    dynamodb:index:ReadCapacityUnits - The provisioned read capacity for a DynamoDB global secondary index.
    dynamodb:index:WriteCapacityUni"""

    scaling_policies: Optional[list[AutoscalingPlansScalingPolicy]] = Field(default=UNSET, alias="ScalingPolicies")
    """The scaling policies."""

    scaling_status_code: ScalingStatusCodeOrStr = Field(alias="ScalingStatusCode")
    """The scaling status of the resource. Active - The scaling configuration is active. Inactive - The scaling
    configuration is not active because the scaling plan is being created or the scaling configuration could not be
    applied. Check the status message for more information. PartiallyActive - The scaling configuration is partially
    active because the scaling plan is being created or deleted or the scaling configuration could not be fully applied.
    Check the status message for more information."""

    scaling_status_message: Optional[str] = Field(default=UNSET, alias="ScalingStatusMessage")
    """A simple message about the current scaling status of the resource."""


class ScalingPlanResourceDict(TypedDict):
    scaling_plan_name: str
    scaling_plan_version: int
    service_namespace: ServiceNamespaceOrStr
    resource_id: str
    scalable_dimension: ScalableDimensionOrStr
    scaling_policies: NotRequired[list[AutoscalingPlansScalingPolicyDict]]
    scaling_status_code: ScalingStatusCodeOrStr
    scaling_status_message: NotRequired[str]
