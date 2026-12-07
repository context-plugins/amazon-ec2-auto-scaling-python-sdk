from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.forecast_data_type import ForecastDataTypeOrStr
from .enums.scalable_dimension_get_scaling_plan_resource_forecast_data_request import (
    ScalableDimensionGetScalingPlanResourceForecastDataRequestOrStr,
)
from .enums.service_namespace_get_scaling_plan_resource_forecast_data_request import (
    ServiceNamespaceGetScalingPlanResourceForecastDataRequestOrStr,
)


class GetScalingPlanResourceForecastDataRequest(SdkBaseModel):
    scaling_plan_name: str = Field(alias="ScalingPlanName")
    """The name of the scaling plan."""

    scaling_plan_version: int = Field(alias="ScalingPlanVersion")
    """The version number of the scaling plan. Currently, the only valid value is 1."""

    service_namespace: ServiceNamespaceGetScalingPlanResourceForecastDataRequestOrStr = Field(alias="ServiceNamespace")
    """The namespace of the AWS service. The only valid value is autoscaling."""

    resource_id: str = Field(alias="ResourceId")
    """The ID of the resource. This string consists of a prefix (autoScalingGroup) followed by the name of a specified
    Auto Scaling group (my-asg). Example: autoScalingGroup/my-asg."""

    scalable_dimension: ScalableDimensionGetScalingPlanResourceForecastDataRequestOrStr = Field(
        alias="ScalableDimension"
    )
    """The scalable dimension for the resource. The only valid value is autoscaling:autoScalingGroup:DesiredCapacity."""

    forecast_data_type: ForecastDataTypeOrStr = Field(alias="ForecastDataType")
    """The type of forecast data to get. LoadForecast: The load metric forecast. CapacityForecast: The capacity
    forecast. ScheduledActionMinCapacity: The minimum capacity for each scheduled scaling action. This data is
    calculated as the larger of two values: the capacity forecast or the minimum capacity in the scaling instruction.
    ScheduledActionMaxCapacity: The maximum capacity for each scheduled scaling action. The calculation used is
    determined by the predictive scaling maximum capacity behavior setting in the scaling instruction."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The inclusive start time of the time range for the forecast data to get. The date and time can be at most 56 days
    before the current date and time."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The exclusive end time of the time range for the forecast data to get. The maximum time duration between the
    start and end time is seven days. Although this parameter can accept a date and time that is more than two days in
    the future, the availability of forecast data has limits. AWS Auto Scaling only issues forecasts for periods of two
    days in advance."""


class GetScalingPlanResourceForecastDataRequestDict(TypedDict):
    scaling_plan_name: str
    scaling_plan_version: int
    service_namespace: ServiceNamespaceGetScalingPlanResourceForecastDataRequestOrStr
    resource_id: str
    scalable_dimension: ScalableDimensionGetScalingPlanResourceForecastDataRequestOrStr
    forecast_data_type: ForecastDataTypeOrStr
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
