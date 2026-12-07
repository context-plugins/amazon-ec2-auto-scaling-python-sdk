from .accelerator_manufacturer import AcceleratorManufacturer, AcceleratorManufacturerOrStr
from .accelerator_name import AcceleratorName, AcceleratorNameOrStr
from .accelerator_type import AcceleratorType, AcceleratorTypeOrStr
from .bare_metal import BareMetal, BareMetalOrStr
from .burstable_performance import BurstablePerformance, BurstablePerformanceOrStr
from .capacity_distribution_strategy import CapacityDistributionStrategy, CapacityDistributionStrategyOrStr
from .capacity_reservation_preference import CapacityReservationPreference, CapacityReservationPreferenceOrStr
from .cpu_manufacturer import CpuManufacturer, CpuManufacturerOrStr
from .deletion_protection import DeletionProtection, DeletionProtectionOrStr
from .deletion_protection_variant_eehtrr import DeletionProtectionVariantEehtrr, DeletionProtectionVariantEehtrrOrStr
from .forecast_data_type import ForecastDataType, ForecastDataTypeOrStr
from .http_endpoint import HttpEndpoint, HttpEndpointOrStr
from .http_tokens import HttpTokens, HttpTokensOrStr
from .impaired_zone_health_check_behavior import ImpairedZoneHealthCheckBehavior, ImpairedZoneHealthCheckBehaviorOrStr
from .instance_generation import InstanceGeneration, InstanceGenerationOrStr
from .lifecycle_state import LifecycleState, LifecycleStateOrStr
from .local_storage import LocalStorage, LocalStorageOrStr
from .local_storage_type import LocalStorageType, LocalStorageTypeOrStr
from .max_capacity_breach_behavior import MaxCapacityBreachBehavior, MaxCapacityBreachBehaviorOrStr
from .mode import Mode, ModeOrStr
from .pool_state import PoolState, PoolStateOrStr
from .pool_state_variant_wqrdss import PoolStateVariantWqrdss, PoolStateVariantWqrdssOrStr
from .predefined_load_metric_type import PredefinedLoadMetricType, PredefinedLoadMetricTypeOrStr
from .predefined_metric_type import PredefinedMetricType, PredefinedMetricTypeOrStr
from .predefined_metric_type_predefined_metric_specification import (
    PredefinedMetricTypePredefinedMetricSpecification,
    PredefinedMetricTypePredefinedMetricSpecificationOrStr,
)
from .predefined_metric_type_predictive_scaling_predefined_load_metric import (
    PredefinedMetricTypePredictiveScalingPredefinedLoadMetric,
    PredefinedMetricTypePredictiveScalingPredefinedLoadMetricOrStr,
)
from .predefined_metric_type_predictive_scaling_predefined_metric_pair import (
    PredefinedMetricTypePredictiveScalingPredefinedMetricPair,
    PredefinedMetricTypePredictiveScalingPredefinedMetricPairOrStr,
)
from .predefined_metric_type_predictive_scaling_predefined_scaling_metric import (
    PredefinedMetricTypePredictiveScalingPredefinedScalingMetric,
    PredefinedMetricTypePredictiveScalingPredefinedScalingMetricOrStr,
)
from .predefined_scaling_metric_type import PredefinedScalingMetricType, PredefinedScalingMetricTypeOrStr
from .predictive_scaling_max_capacity_behavior import (
    PredictiveScalingMaxCapacityBehavior,
    PredictiveScalingMaxCapacityBehaviorOrStr,
)
from .predictive_scaling_mode import PredictiveScalingMode, PredictiveScalingModeOrStr
from .retry_strategy import RetryStrategy, RetryStrategyOrStr
from .scalable_dimension import ScalableDimension, ScalableDimensionOrStr
from .scalable_dimension_auto_scaling_scaling_plan_api import (
    ScalableDimensionAutoScalingScalingPlanApi,
    ScalableDimensionAutoScalingScalingPlanApiOrStr,
)
from .scalable_dimension_get_scaling_plan_resource_forecast_data_request import (
    ScalableDimensionGetScalingPlanResourceForecastDataRequest,
    ScalableDimensionGetScalingPlanResourceForecastDataRequestOrStr,
)
from .scale_in_protected_instances import ScaleInProtectedInstances, ScaleInProtectedInstancesOrStr
from .scaling_policy_update_behavior import ScalingPolicyUpdateBehavior, ScalingPolicyUpdateBehaviorOrStr
from .scaling_status_code import ScalingStatusCode, ScalingStatusCodeOrStr
from .service_namespace import ServiceNamespace, ServiceNamespaceOrStr
from .service_namespace_get_scaling_plan_resource_forecast_data_request import (
    ServiceNamespaceGetScalingPlanResourceForecastDataRequest,
    ServiceNamespaceGetScalingPlanResourceForecastDataRequestOrStr,
)
from .standby_instances import StandbyInstances, StandbyInstancesOrStr
from .statistic import Statistic, StatisticOrStr
from .statistic_customized_load_metric_specification import (
    StatisticCustomizedLoadMetricSpecification,
    StatisticCustomizedLoadMetricSpecificationOrStr,
)
from .status import Status, StatusOrStr
from .status_auto_scaling_operations_api import StatusAutoScalingOperationsApi, StatusAutoScalingOperationsApiOrStr
from .status_code import StatusCode, StatusCodeOrStr
from .status_code_auto_scaling_scaling_plan_api import (
    StatusCodeAutoScalingScalingPlanApi,
    StatusCodeAutoScalingScalingPlanApiOrStr,
)
from .strategy import Strategy, StrategyOrStr
from .strategy_variant_ecewff import StrategyVariantEcewff, StrategyVariantEcewffOrStr
from .target_capacity_type import TargetCapacityType, TargetCapacityTypeOrStr
from .terminate_hook_abandon import TerminateHookAbandon, TerminateHookAbandonOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_auto_scaling_scaling_plan_api import (
    XAmzTargetAutoScalingScalingPlanApi,
    XAmzTargetAutoScalingScalingPlanApiOrStr,
)
from .x_amz_target_delete_scaling_plan import XAmzTargetDeleteScalingPlan, XAmzTargetDeleteScalingPlanOrStr
from .x_amz_target_describe_scaling_plans import XAmzTargetDescribeScalingPlans, XAmzTargetDescribeScalingPlansOrStr
from .x_amz_target_get_scaling_plan_resource_forecast_data import (
    XAmzTargetGetScalingPlanResourceForecastData,
    XAmzTargetGetScalingPlanResourceForecastDataOrStr,
)
from .x_amz_target_update_scaling_plan import XAmzTargetUpdateScalingPlan, XAmzTargetUpdateScalingPlanOrStr

__all__ = [
    "AcceleratorManufacturer",
    "AcceleratorManufacturerOrStr",
    "AcceleratorName",
    "AcceleratorNameOrStr",
    "AcceleratorType",
    "AcceleratorTypeOrStr",
    "BareMetal",
    "BareMetalOrStr",
    "BurstablePerformance",
    "BurstablePerformanceOrStr",
    "CapacityDistributionStrategy",
    "CapacityDistributionStrategyOrStr",
    "CapacityReservationPreference",
    "CapacityReservationPreferenceOrStr",
    "CpuManufacturer",
    "CpuManufacturerOrStr",
    "DeletionProtection",
    "DeletionProtectionOrStr",
    "DeletionProtectionVariantEehtrr",
    "DeletionProtectionVariantEehtrrOrStr",
    "ForecastDataType",
    "ForecastDataTypeOrStr",
    "HttpEndpoint",
    "HttpEndpointOrStr",
    "HttpTokens",
    "HttpTokensOrStr",
    "ImpairedZoneHealthCheckBehavior",
    "ImpairedZoneHealthCheckBehaviorOrStr",
    "InstanceGeneration",
    "InstanceGenerationOrStr",
    "LifecycleState",
    "LifecycleStateOrStr",
    "LocalStorage",
    "LocalStorageOrStr",
    "LocalStorageType",
    "LocalStorageTypeOrStr",
    "MaxCapacityBreachBehavior",
    "MaxCapacityBreachBehaviorOrStr",
    "Mode",
    "ModeOrStr",
    "PoolState",
    "PoolStateOrStr",
    "PoolStateVariantWqrdss",
    "PoolStateVariantWqrdssOrStr",
    "PredefinedLoadMetricType",
    "PredefinedLoadMetricTypeOrStr",
    "PredefinedMetricType",
    "PredefinedMetricTypeOrStr",
    "PredefinedMetricTypePredefinedMetricSpecification",
    "PredefinedMetricTypePredefinedMetricSpecificationOrStr",
    "PredefinedMetricTypePredictiveScalingPredefinedLoadMetric",
    "PredefinedMetricTypePredictiveScalingPredefinedLoadMetricOrStr",
    "PredefinedMetricTypePredictiveScalingPredefinedMetricPair",
    "PredefinedMetricTypePredictiveScalingPredefinedMetricPairOrStr",
    "PredefinedMetricTypePredictiveScalingPredefinedScalingMetric",
    "PredefinedMetricTypePredictiveScalingPredefinedScalingMetricOrStr",
    "PredefinedScalingMetricType",
    "PredefinedScalingMetricTypeOrStr",
    "PredictiveScalingMaxCapacityBehavior",
    "PredictiveScalingMaxCapacityBehaviorOrStr",
    "PredictiveScalingMode",
    "PredictiveScalingModeOrStr",
    "RetryStrategy",
    "RetryStrategyOrStr",
    "ScalableDimension",
    "ScalableDimensionAutoScalingScalingPlanApi",
    "ScalableDimensionAutoScalingScalingPlanApiOrStr",
    "ScalableDimensionGetScalingPlanResourceForecastDataRequest",
    "ScalableDimensionGetScalingPlanResourceForecastDataRequestOrStr",
    "ScalableDimensionOrStr",
    "ScaleInProtectedInstances",
    "ScaleInProtectedInstancesOrStr",
    "ScalingPolicyUpdateBehavior",
    "ScalingPolicyUpdateBehaviorOrStr",
    "ScalingStatusCode",
    "ScalingStatusCodeOrStr",
    "ServiceNamespace",
    "ServiceNamespaceGetScalingPlanResourceForecastDataRequest",
    "ServiceNamespaceGetScalingPlanResourceForecastDataRequestOrStr",
    "ServiceNamespaceOrStr",
    "StandbyInstances",
    "StandbyInstancesOrStr",
    "Statistic",
    "StatisticCustomizedLoadMetricSpecification",
    "StatisticCustomizedLoadMetricSpecificationOrStr",
    "StatisticOrStr",
    "Status",
    "StatusAutoScalingOperationsApi",
    "StatusAutoScalingOperationsApiOrStr",
    "StatusCode",
    "StatusCodeAutoScalingScalingPlanApi",
    "StatusCodeAutoScalingScalingPlanApiOrStr",
    "StatusCodeOrStr",
    "StatusOrStr",
    "Strategy",
    "StrategyOrStr",
    "StrategyVariantEcewff",
    "StrategyVariantEcewffOrStr",
    "TargetCapacityType",
    "TargetCapacityTypeOrStr",
    "TerminateHookAbandon",
    "TerminateHookAbandonOrStr",
    "XAmzTarget",
    "XAmzTargetAutoScalingScalingPlanApi",
    "XAmzTargetAutoScalingScalingPlanApiOrStr",
    "XAmzTargetDeleteScalingPlan",
    "XAmzTargetDeleteScalingPlanOrStr",
    "XAmzTargetDescribeScalingPlans",
    "XAmzTargetDescribeScalingPlansOrStr",
    "XAmzTargetGetScalingPlanResourceForecastData",
    "XAmzTargetGetScalingPlanResourceForecastDataOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetUpdateScalingPlan",
    "XAmzTargetUpdateScalingPlanOrStr",
]
