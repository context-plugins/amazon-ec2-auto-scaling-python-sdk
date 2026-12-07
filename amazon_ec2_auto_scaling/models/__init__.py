from . import enums
from .accelerator_count_request import AcceleratorCountRequest, AcceleratorCountRequestDict
from .accelerator_total_memory_mi_b_request import (
    AcceleratorTotalMemoryMiBRequest,
    AcceleratorTotalMemoryMiBRequestDict,
)
from .account_setting import AccountSetting, AccountSettingDict
from .action_attach_instances_request import ActionAttachInstancesRequest, ActionAttachInstancesRequestDict
from .action_attach_load_balancer_target_groups_request import (
    ActionAttachLoadBalancerTargetGroupsRequest,
    ActionAttachLoadBalancerTargetGroupsRequestDict,
)
from .action_attach_load_balancers_request import ActionAttachLoadBalancersRequest, ActionAttachLoadBalancersRequestDict
from .action_attach_traffic_sources_request import (
    ActionAttachTrafficSourcesRequest,
    ActionAttachTrafficSourcesRequestDict,
)
from .action_batch_delete_scheduled_action_request import (
    ActionBatchDeleteScheduledActionRequest,
    ActionBatchDeleteScheduledActionRequestDict,
)
from .action_batch_put_scheduled_update_group_action_request import (
    ActionBatchPutScheduledUpdateGroupActionRequest,
    ActionBatchPutScheduledUpdateGroupActionRequestDict,
)
from .action_cancel_instance_refresh_request import (
    ActionCancelInstanceRefreshRequest,
    ActionCancelInstanceRefreshRequestDict,
)
from .action_complete_lifecycle_action_request import (
    ActionCompleteLifecycleActionRequest,
    ActionCompleteLifecycleActionRequestDict,
)
from .action_create_auto_scaling_group_request import (
    ActionCreateAutoScalingGroupRequest,
    ActionCreateAutoScalingGroupRequestDict,
)
from .action_create_launch_configuration_request import (
    ActionCreateLaunchConfigurationRequest,
    ActionCreateLaunchConfigurationRequestDict,
)
from .action_create_or_update_tags_request import ActionCreateOrUpdateTagsRequest, ActionCreateOrUpdateTagsRequestDict
from .action_delete_auto_scaling_group_request import (
    ActionDeleteAutoScalingGroupRequest,
    ActionDeleteAutoScalingGroupRequestDict,
)
from .action_delete_launch_configuration_request import (
    ActionDeleteLaunchConfigurationRequest,
    ActionDeleteLaunchConfigurationRequestDict,
)
from .action_delete_lifecycle_hook_request import ActionDeleteLifecycleHookRequest, ActionDeleteLifecycleHookRequestDict
from .action_delete_notification_configuration_request import (
    ActionDeleteNotificationConfigurationRequest,
    ActionDeleteNotificationConfigurationRequestDict,
)
from .action_delete_policy_request import ActionDeletePolicyRequest, ActionDeletePolicyRequestDict
from .action_delete_scheduled_action_request import (
    ActionDeleteScheduledActionRequest,
    ActionDeleteScheduledActionRequestDict,
)
from .action_delete_tags_request import ActionDeleteTagsRequest, ActionDeleteTagsRequestDict
from .action_delete_warm_pool_request import ActionDeleteWarmPoolRequest, ActionDeleteWarmPoolRequestDict
from .action_describe_account_limits_request import (
    ActionDescribeAccountLimitsRequest,
    ActionDescribeAccountLimitsRequestDict,
)
from .action_describe_account_settings_request import (
    ActionDescribeAccountSettingsRequest,
    ActionDescribeAccountSettingsRequestDict,
)
from .action_describe_adjustment_types_request import (
    ActionDescribeAdjustmentTypesRequest,
    ActionDescribeAdjustmentTypesRequestDict,
)
from .action_describe_auto_scaling_groups_request import (
    ActionDescribeAutoScalingGroupsRequest,
    ActionDescribeAutoScalingGroupsRequestDict,
)
from .action_describe_auto_scaling_instances_request import (
    ActionDescribeAutoScalingInstancesRequest,
    ActionDescribeAutoScalingInstancesRequestDict,
)
from .action_describe_auto_scaling_notification_types_request import (
    ActionDescribeAutoScalingNotificationTypesRequest,
    ActionDescribeAutoScalingNotificationTypesRequestDict,
)
from .action_describe_instance_refreshes_request import (
    ActionDescribeInstanceRefreshesRequest,
    ActionDescribeInstanceRefreshesRequestDict,
)
from .action_describe_launch_configurations_request import (
    ActionDescribeLaunchConfigurationsRequest,
    ActionDescribeLaunchConfigurationsRequestDict,
)
from .action_describe_lifecycle_hook_types_request import (
    ActionDescribeLifecycleHookTypesRequest,
    ActionDescribeLifecycleHookTypesRequestDict,
)
from .action_describe_lifecycle_hooks_request import (
    ActionDescribeLifecycleHooksRequest,
    ActionDescribeLifecycleHooksRequestDict,
)
from .action_describe_load_balancer_target_groups_request import (
    ActionDescribeLoadBalancerTargetGroupsRequest,
    ActionDescribeLoadBalancerTargetGroupsRequestDict,
)
from .action_describe_load_balancers_request import (
    ActionDescribeLoadBalancersRequest,
    ActionDescribeLoadBalancersRequestDict,
)
from .action_describe_metric_collection_types_request import (
    ActionDescribeMetricCollectionTypesRequest,
    ActionDescribeMetricCollectionTypesRequestDict,
)
from .action_describe_notification_configurations_request import (
    ActionDescribeNotificationConfigurationsRequest,
    ActionDescribeNotificationConfigurationsRequestDict,
)
from .action_describe_policies_request import ActionDescribePoliciesRequest, ActionDescribePoliciesRequestDict
from .action_describe_scaling_activities_request import (
    ActionDescribeScalingActivitiesRequest,
    ActionDescribeScalingActivitiesRequestDict,
)
from .action_describe_scaling_process_types_request import (
    ActionDescribeScalingProcessTypesRequest,
    ActionDescribeScalingProcessTypesRequestDict,
)
from .action_describe_scheduled_actions_request import (
    ActionDescribeScheduledActionsRequest,
    ActionDescribeScheduledActionsRequestDict,
)
from .action_describe_tags_request import ActionDescribeTagsRequest, ActionDescribeTagsRequestDict
from .action_describe_termination_policy_types_request import (
    ActionDescribeTerminationPolicyTypesRequest,
    ActionDescribeTerminationPolicyTypesRequestDict,
)
from .action_describe_traffic_sources_request import (
    ActionDescribeTrafficSourcesRequest,
    ActionDescribeTrafficSourcesRequestDict,
)
from .action_describe_warm_pool_request import ActionDescribeWarmPoolRequest, ActionDescribeWarmPoolRequestDict
from .action_detach_instances_request import ActionDetachInstancesRequest, ActionDetachInstancesRequestDict
from .action_detach_load_balancer_target_groups_request import (
    ActionDetachLoadBalancerTargetGroupsRequest,
    ActionDetachLoadBalancerTargetGroupsRequestDict,
)
from .action_detach_load_balancers_request import ActionDetachLoadBalancersRequest, ActionDetachLoadBalancersRequestDict
from .action_detach_traffic_sources_request import (
    ActionDetachTrafficSourcesRequest,
    ActionDetachTrafficSourcesRequestDict,
)
from .action_disable_metrics_collection_request import (
    ActionDisableMetricsCollectionRequest,
    ActionDisableMetricsCollectionRequestDict,
)
from .action_enable_metrics_collection_request import (
    ActionEnableMetricsCollectionRequest,
    ActionEnableMetricsCollectionRequestDict,
)
from .action_enter_standby_request import ActionEnterStandbyRequest, ActionEnterStandbyRequestDict
from .action_execute_policy_request import ActionExecutePolicyRequest, ActionExecutePolicyRequestDict
from .action_exit_standby_request import ActionExitStandbyRequest, ActionExitStandbyRequestDict
from .action_get_predictive_scaling_forecast_request import (
    ActionGetPredictiveScalingForecastRequest,
    ActionGetPredictiveScalingForecastRequestDict,
)
from .action_launch_instances_request import ActionLaunchInstancesRequest, ActionLaunchInstancesRequestDict
from .action_put_account_setting_request import ActionPutAccountSettingRequest, ActionPutAccountSettingRequestDict
from .action_put_lifecycle_hook_request import ActionPutLifecycleHookRequest, ActionPutLifecycleHookRequestDict
from .action_put_notification_configuration_request import (
    ActionPutNotificationConfigurationRequest,
    ActionPutNotificationConfigurationRequestDict,
)
from .action_put_scaling_policy_request import ActionPutScalingPolicyRequest, ActionPutScalingPolicyRequestDict
from .action_put_scheduled_update_group_action_request import (
    ActionPutScheduledUpdateGroupActionRequest,
    ActionPutScheduledUpdateGroupActionRequestDict,
)
from .action_put_warm_pool_request import ActionPutWarmPoolRequest, ActionPutWarmPoolRequestDict
from .action_record_lifecycle_action_heartbeat_request import (
    ActionRecordLifecycleActionHeartbeatRequest,
    ActionRecordLifecycleActionHeartbeatRequestDict,
)
from .action_resume_processes_request import ActionResumeProcessesRequest, ActionResumeProcessesRequestDict
from .action_rollback_instance_refresh_request import (
    ActionRollbackInstanceRefreshRequest,
    ActionRollbackInstanceRefreshRequestDict,
)
from .action_set_desired_capacity_request import ActionSetDesiredCapacityRequest, ActionSetDesiredCapacityRequestDict
from .action_set_instance_health_request import ActionSetInstanceHealthRequest, ActionSetInstanceHealthRequestDict
from .action_set_instance_protection_request import (
    ActionSetInstanceProtectionRequest,
    ActionSetInstanceProtectionRequestDict,
)
from .action_start_instance_refresh_request import (
    ActionStartInstanceRefreshRequest,
    ActionStartInstanceRefreshRequestDict,
)
from .action_suspend_processes_request import ActionSuspendProcessesRequest, ActionSuspendProcessesRequestDict
from .action_terminate_instance_in_auto_scaling_group_request import (
    ActionTerminateInstanceInAutoScalingGroupRequest,
    ActionTerminateInstanceInAutoScalingGroupRequestDict,
)
from .action_update_auto_scaling_group_request import (
    ActionUpdateAutoScalingGroupRequest,
    ActionUpdateAutoScalingGroupRequestDict,
)
from .active_instance_refresh_not_found_fault import (
    ActiveInstanceRefreshNotFoundFault,
    ActiveInstanceRefreshNotFoundFaultDict,
)
from .active_instance_refresh_not_found_fault_error import (
    ActiveInstanceRefreshNotFoundFaultError,
    ActiveInstanceRefreshNotFoundFaultErrorDict,
)
from .activities_type import ActivitiesType, ActivitiesTypeDict
from .activity import Activity, ActivityDict
from .activity_type import ActivityType, ActivityTypeDict
from .adjustment_type import AdjustmentType, AdjustmentTypeDict
from .alarm import Alarm, AlarmDict
from .alarm_specification import AlarmSpecification, AlarmSpecificationDict
from .already_exists_fault import AlreadyExistsFault, AlreadyExistsFaultDict
from .already_exists_fault_error import AlreadyExistsFaultError, AlreadyExistsFaultErrorDict
from .application_source import ApplicationSource, ApplicationSourceDict
from .attach_instances_query import AttachInstancesQuery, AttachInstancesQueryDict
from .attach_load_balancer_target_groups_type import (
    AttachLoadBalancerTargetGroupsType,
    AttachLoadBalancerTargetGroupsTypeDict,
)
from .attach_load_balancers_type import AttachLoadBalancersType, AttachLoadBalancersTypeDict
from .attach_traffic_sources_type import AttachTrafficSourcesType, AttachTrafficSourcesTypeDict
from .auto_scaling_group import AutoScalingGroup, AutoScalingGroupDict
from .auto_scaling_group_names_type import AutoScalingGroupNamesType, AutoScalingGroupNamesTypeDict
from .auto_scaling_groups_type import AutoScalingGroupsType, AutoScalingGroupsTypeDict
from .auto_scaling_instance_details import AutoScalingInstanceDetails, AutoScalingInstanceDetailsDict
from .auto_scaling_instances_type import AutoScalingInstancesType, AutoScalingInstancesTypeDict
from .autoscaling_plans_scaling_policy import AutoscalingPlansScalingPolicy, AutoscalingPlansScalingPolicyDict
from .autoscaling_plans_target_tracking_configuration import (
    AutoscalingPlansTargetTrackingConfiguration,
    AutoscalingPlansTargetTrackingConfigurationDict,
)
from .availability_zone_distribution import AvailabilityZoneDistribution, AvailabilityZoneDistributionDict
from .availability_zone_impairment_policy import AvailabilityZoneImpairmentPolicy, AvailabilityZoneImpairmentPolicyDict
from .baseline_ebs_bandwidth_mbps_request import BaselineEbsBandwidthMbpsRequest, BaselineEbsBandwidthMbpsRequestDict
from .baseline_performance_factors_request import (
    BaselinePerformanceFactorsRequest,
    BaselinePerformanceFactorsRequestDict,
)
from .batch_delete_scheduled_action_answer import BatchDeleteScheduledActionAnswer, BatchDeleteScheduledActionAnswerDict
from .batch_delete_scheduled_action_type import BatchDeleteScheduledActionType, BatchDeleteScheduledActionTypeDict
from .batch_put_scheduled_update_group_action_answer import (
    BatchPutScheduledUpdateGroupActionAnswer,
    BatchPutScheduledUpdateGroupActionAnswerDict,
)
from .batch_put_scheduled_update_group_action_type import (
    BatchPutScheduledUpdateGroupActionType,
    BatchPutScheduledUpdateGroupActionTypeDict,
)
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .cancel_instance_refresh_answer import CancelInstanceRefreshAnswer, CancelInstanceRefreshAnswerDict
from .cancel_instance_refresh_type import CancelInstanceRefreshType, CancelInstanceRefreshTypeDict
from .capacity_forecast import CapacityForecast, CapacityForecastDict
from .capacity_reservation_specification import CapacityReservationSpecification, CapacityReservationSpecificationDict
from .capacity_reservation_target import CapacityReservationTarget, CapacityReservationTargetDict
from .complete_lifecycle_action_type import CompleteLifecycleActionType, CompleteLifecycleActionTypeDict
from .concurrent_update_exception import ConcurrentUpdateException, ConcurrentUpdateExceptionDict
from .concurrent_update_exception_error import ConcurrentUpdateExceptionError, ConcurrentUpdateExceptionErrorDict
from .cpu_performance_factor_request import CpuPerformanceFactorRequest, CpuPerformanceFactorRequestDict
from .create_auto_scaling_group_type import CreateAutoScalingGroupType, CreateAutoScalingGroupTypeDict
from .create_launch_configuration_type import CreateLaunchConfigurationType, CreateLaunchConfigurationTypeDict
from .create_or_update_tags_type import CreateOrUpdateTagsType, CreateOrUpdateTagsTypeDict
from .create_scaling_plan_request import CreateScalingPlanRequest, CreateScalingPlanRequestDict
from .create_scaling_plan_response import CreateScalingPlanResponse, CreateScalingPlanResponseDict
from .customized_load_metric_specification import (
    CustomizedLoadMetricSpecification,
    CustomizedLoadMetricSpecificationDict,
)
from .customized_metric_specification import CustomizedMetricSpecification, CustomizedMetricSpecificationDict
from .customized_scaling_metric_specification import (
    CustomizedScalingMetricSpecification,
    CustomizedScalingMetricSpecificationDict,
)
from .datapoint import Datapoint, DatapointDict
from .delete_auto_scaling_group_type import DeleteAutoScalingGroupType, DeleteAutoScalingGroupTypeDict
from .delete_lifecycle_hook_type import DeleteLifecycleHookType, DeleteLifecycleHookTypeDict
from .delete_notification_configuration_type import (
    DeleteNotificationConfigurationType,
    DeleteNotificationConfigurationTypeDict,
)
from .delete_policy_type import DeletePolicyType, DeletePolicyTypeDict
from .delete_scaling_plan_request import DeleteScalingPlanRequest, DeleteScalingPlanRequestDict
from .delete_scheduled_action_type import DeleteScheduledActionType, DeleteScheduledActionTypeDict
from .delete_tags_type import DeleteTagsType, DeleteTagsTypeDict
from .delete_warm_pool_type import DeleteWarmPoolType, DeleteWarmPoolTypeDict
from .describe_account_limits_answer import DescribeAccountLimitsAnswer, DescribeAccountLimitsAnswerDict
from .describe_account_settings_answer import DescribeAccountSettingsAnswer, DescribeAccountSettingsAnswerDict
from .describe_account_settings_type import DescribeAccountSettingsType, DescribeAccountSettingsTypeDict
from .describe_adjustment_types_answer import DescribeAdjustmentTypesAnswer, DescribeAdjustmentTypesAnswerDict
from .describe_auto_scaling_instances_type import DescribeAutoScalingInstancesType, DescribeAutoScalingInstancesTypeDict
from .describe_auto_scaling_notification_types_answer import (
    DescribeAutoScalingNotificationTypesAnswer,
    DescribeAutoScalingNotificationTypesAnswerDict,
)
from .describe_instance_refreshes_answer import DescribeInstanceRefreshesAnswer, DescribeInstanceRefreshesAnswerDict
from .describe_instance_refreshes_type import DescribeInstanceRefreshesType, DescribeInstanceRefreshesTypeDict
from .describe_lifecycle_hook_types_answer import DescribeLifecycleHookTypesAnswer, DescribeLifecycleHookTypesAnswerDict
from .describe_lifecycle_hooks_answer import DescribeLifecycleHooksAnswer, DescribeLifecycleHooksAnswerDict
from .describe_lifecycle_hooks_type import DescribeLifecycleHooksType, DescribeLifecycleHooksTypeDict
from .describe_load_balancer_target_groups_request import (
    DescribeLoadBalancerTargetGroupsRequest,
    DescribeLoadBalancerTargetGroupsRequestDict,
)
from .describe_load_balancer_target_groups_response import (
    DescribeLoadBalancerTargetGroupsResponse,
    DescribeLoadBalancerTargetGroupsResponseDict,
)
from .describe_load_balancers_request import DescribeLoadBalancersRequest, DescribeLoadBalancersRequestDict
from .describe_load_balancers_response import DescribeLoadBalancersResponse, DescribeLoadBalancersResponseDict
from .describe_metric_collection_types_answer import (
    DescribeMetricCollectionTypesAnswer,
    DescribeMetricCollectionTypesAnswerDict,
)
from .describe_notification_configurations_answer import (
    DescribeNotificationConfigurationsAnswer,
    DescribeNotificationConfigurationsAnswerDict,
)
from .describe_notification_configurations_type import (
    DescribeNotificationConfigurationsType,
    DescribeNotificationConfigurationsTypeDict,
)
from .describe_policies_type import DescribePoliciesType, DescribePoliciesTypeDict
from .describe_scaling_activities_type import DescribeScalingActivitiesType, DescribeScalingActivitiesTypeDict
from .describe_scaling_plan_resources_request import (
    DescribeScalingPlanResourcesRequest,
    DescribeScalingPlanResourcesRequestDict,
)
from .describe_scaling_plan_resources_response import (
    DescribeScalingPlanResourcesResponse,
    DescribeScalingPlanResourcesResponseDict,
)
from .describe_scaling_plans_request import DescribeScalingPlansRequest, DescribeScalingPlansRequestDict
from .describe_scaling_plans_response import DescribeScalingPlansResponse, DescribeScalingPlansResponseDict
from .describe_scheduled_actions_type import DescribeScheduledActionsType, DescribeScheduledActionsTypeDict
from .describe_tags_type import DescribeTagsType, DescribeTagsTypeDict
from .describe_termination_policy_types_answer import (
    DescribeTerminationPolicyTypesAnswer,
    DescribeTerminationPolicyTypesAnswerDict,
)
from .describe_traffic_sources_request import DescribeTrafficSourcesRequest, DescribeTrafficSourcesRequestDict
from .describe_traffic_sources_response import DescribeTrafficSourcesResponse, DescribeTrafficSourcesResponseDict
from .describe_warm_pool_answer import DescribeWarmPoolAnswer, DescribeWarmPoolAnswerDict
from .describe_warm_pool_type import DescribeWarmPoolType, DescribeWarmPoolTypeDict
from .desired_configuration import DesiredConfiguration, DesiredConfigurationDict
from .detach_instances_answer import DetachInstancesAnswer, DetachInstancesAnswerDict
from .detach_instances_query import DetachInstancesQuery, DetachInstancesQueryDict
from .detach_load_balancer_target_groups_type import (
    DetachLoadBalancerTargetGroupsType,
    DetachLoadBalancerTargetGroupsTypeDict,
)
from .detach_load_balancers_type import DetachLoadBalancersType, DetachLoadBalancersTypeDict
from .detach_traffic_sources_type import DetachTrafficSourcesType, DetachTrafficSourcesTypeDict
from .disable_metrics_collection_query import DisableMetricsCollectionQuery, DisableMetricsCollectionQueryDict
from .distribution_segment import DistributionSegment, DistributionSegmentDict
from .ebs import Ebs, EbsDict
from .enable_metrics_collection_query import EnableMetricsCollectionQuery, EnableMetricsCollectionQueryDict
from .enabled_metric import EnabledMetric, EnabledMetricDict
from .enter_standby_answer import EnterStandbyAnswer, EnterStandbyAnswerDict
from .enter_standby_query import EnterStandbyQuery, EnterStandbyQueryDict
from .execute_policy_type import ExecutePolicyType, ExecutePolicyTypeDict
from .exit_standby_answer import ExitStandbyAnswer, ExitStandbyAnswerDict
from .exit_standby_query import ExitStandbyQuery, ExitStandbyQueryDict
from .failed_scheduled_update_group_action_request import (
    FailedScheduledUpdateGroupActionRequest,
    FailedScheduledUpdateGroupActionRequestDict,
)
from .filter import Filter, FilterDict
from .get_predictive_scaling_forecast_answer import (
    GetPredictiveScalingForecastAnswer,
    GetPredictiveScalingForecastAnswerDict,
)
from .get_predictive_scaling_forecast_type import GetPredictiveScalingForecastType, GetPredictiveScalingForecastTypeDict
from .get_scaling_plan_resource_forecast_data_request import (
    GetScalingPlanResourceForecastDataRequest,
    GetScalingPlanResourceForecastDataRequestDict,
)
from .get_scaling_plan_resource_forecast_data_response import (
    GetScalingPlanResourceForecastDataResponse,
    GetScalingPlanResourceForecastDataResponseDict,
)
from .idempotent_call_in_progress_fault import IdempotentCallInProgressFault, IdempotentCallInProgressFaultDict
from .idempotent_call_in_progress_fault_error import (
    IdempotentCallInProgressFaultError,
    IdempotentCallInProgressFaultErrorDict,
)
from .idempotent_parameter_mismatch_error import IdempotentParameterMismatchError, IdempotentParameterMismatchErrorDict
from .idempotent_parameter_mismatch_error_error import (
    IdempotentParameterMismatchErrorError,
    IdempotentParameterMismatchErrorErrorDict,
)
from .instance import Instance, InstanceDict
from .instance_collection import InstanceCollection, InstanceCollectionDict
from .instance_lifecycle_policy import InstanceLifecyclePolicy, InstanceLifecyclePolicyDict
from .instance_maintenance_policy import InstanceMaintenancePolicy, InstanceMaintenancePolicyDict
from .instance_metadata_options import InstanceMetadataOptions, InstanceMetadataOptionsDict
from .instance_monitoring import InstanceMonitoring, InstanceMonitoringDict
from .instance_refresh import InstanceRefresh, InstanceRefreshDict
from .instance_refresh_in_progress_fault import InstanceRefreshInProgressFault, InstanceRefreshInProgressFaultDict
from .instance_refresh_in_progress_fault_error import (
    InstanceRefreshInProgressFaultError,
    InstanceRefreshInProgressFaultErrorDict,
)
from .instance_refresh_live_pool_progress import InstanceRefreshLivePoolProgress, InstanceRefreshLivePoolProgressDict
from .instance_refresh_progress_details import InstanceRefreshProgressDetails, InstanceRefreshProgressDetailsDict
from .instance_refresh_warm_pool_progress import InstanceRefreshWarmPoolProgress, InstanceRefreshWarmPoolProgressDict
from .instance_requirements import InstanceRequirements, InstanceRequirementsDict
from .instance_reuse_policy import InstanceReusePolicy, InstanceReusePolicyDict
from .instances_distribution import InstancesDistribution, InstancesDistributionDict
from .internal_service_exception import InternalServiceException, InternalServiceExceptionDict
from .internal_service_exception_error import InternalServiceExceptionError, InternalServiceExceptionErrorDict
from .invalid_next_token import InvalidNextToken, InvalidNextTokenDict
from .invalid_next_token_error import InvalidNextTokenError, InvalidNextTokenErrorDict
from .invalid_next_token_exception import InvalidNextTokenException, InvalidNextTokenExceptionDict
from .invalid_next_token_exception_error import InvalidNextTokenExceptionError, InvalidNextTokenExceptionErrorDict
from .launch_configuration import LaunchConfiguration, LaunchConfigurationDict
from .launch_configuration_name_type import LaunchConfigurationNameType, LaunchConfigurationNameTypeDict
from .launch_configuration_names_type import LaunchConfigurationNamesType, LaunchConfigurationNamesTypeDict
from .launch_configurations_type import LaunchConfigurationsType, LaunchConfigurationsTypeDict
from .launch_instances_error import LaunchInstancesError, LaunchInstancesErrorDict
from .launch_instances_request import LaunchInstancesRequest, LaunchInstancesRequestDict
from .launch_instances_result import LaunchInstancesResult, LaunchInstancesResultDict
from .launch_template import LaunchTemplate, LaunchTemplateDict
from .launch_template_overrides import LaunchTemplateOverrides, LaunchTemplateOverridesDict
from .launch_template_specification import LaunchTemplateSpecification, LaunchTemplateSpecificationDict
from .lifecycle_hook import LifecycleHook, LifecycleHookDict
from .lifecycle_hook_specification import LifecycleHookSpecification, LifecycleHookSpecificationDict
from .limit_exceeded_exception import LimitExceededException, LimitExceededExceptionDict
from .limit_exceeded_exception_error import LimitExceededExceptionError, LimitExceededExceptionErrorDict
from .limit_exceeded_fault import LimitExceededFault, LimitExceededFaultDict
from .limit_exceeded_fault_error import LimitExceededFaultError, LimitExceededFaultErrorDict
from .load_balancer_state import LoadBalancerState, LoadBalancerStateDict
from .load_balancer_target_group_state import LoadBalancerTargetGroupState, LoadBalancerTargetGroupStateDict
from .load_forecast import LoadForecast, LoadForecastDict
from .memory_gi_b_per_v_cpu_request import MemoryGiBPerVCpuRequest, MemoryGiBPerVCpuRequestDict
from .memory_mi_b_request import MemoryMiBRequest, MemoryMiBRequestDict
from .metric import Metric, MetricDict
from .metric_collection_type import MetricCollectionType, MetricCollectionTypeDict
from .metric_data_query import MetricDataQuery, MetricDataQueryDict
from .metric_dimension import MetricDimension, MetricDimensionDict
from .metric_granularity_type import MetricGranularityType, MetricGranularityTypeDict
from .metric_stat import MetricStat, MetricStatDict
from .mixed_instances_policy import MixedInstancesPolicy, MixedInstancesPolicyDict
from .network_bandwidth_gbps_request import NetworkBandwidthGbpsRequest, NetworkBandwidthGbpsRequestDict
from .network_interface_count_request import NetworkInterfaceCountRequest, NetworkInterfaceCountRequestDict
from .notification_configuration import NotificationConfiguration, NotificationConfigurationDict
from .object_not_found_exception import ObjectNotFoundException, ObjectNotFoundExceptionDict
from .object_not_found_exception_error import ObjectNotFoundExceptionError, ObjectNotFoundExceptionErrorDict
from .operator import Operator, OperatorDict
from .performance_factor_reference_request import (
    PerformanceFactorReferenceRequest,
    PerformanceFactorReferenceRequestDict,
)
from .policies_type import PoliciesType, PoliciesTypeDict
from .policy_arn_type import PolicyArnType, PolicyArnTypeDict
from .predefined_load_metric_specification import (
    PredefinedLoadMetricSpecification,
    PredefinedLoadMetricSpecificationDict,
)
from .predefined_metric_specification import PredefinedMetricSpecification, PredefinedMetricSpecificationDict
from .predefined_scaling_metric_specification import (
    PredefinedScalingMetricSpecification,
    PredefinedScalingMetricSpecificationDict,
)
from .predictive_scaling_configuration import PredictiveScalingConfiguration, PredictiveScalingConfigurationDict
from .predictive_scaling_customized_capacity_metric import (
    PredictiveScalingCustomizedCapacityMetric,
    PredictiveScalingCustomizedCapacityMetricDict,
)
from .predictive_scaling_customized_load_metric import (
    PredictiveScalingCustomizedLoadMetric,
    PredictiveScalingCustomizedLoadMetricDict,
)
from .predictive_scaling_customized_scaling_metric import (
    PredictiveScalingCustomizedScalingMetric,
    PredictiveScalingCustomizedScalingMetricDict,
)
from .predictive_scaling_metric_specification import (
    PredictiveScalingMetricSpecification,
    PredictiveScalingMetricSpecificationDict,
)
from .predictive_scaling_predefined_load_metric import (
    PredictiveScalingPredefinedLoadMetric,
    PredictiveScalingPredefinedLoadMetricDict,
)
from .predictive_scaling_predefined_metric_pair import (
    PredictiveScalingPredefinedMetricPair,
    PredictiveScalingPredefinedMetricPairDict,
)
from .predictive_scaling_predefined_metric_pair_auto_scaling_policy_api import (
    PredictiveScalingPredefinedMetricPairAutoScalingPolicyApi,
    PredictiveScalingPredefinedMetricPairAutoScalingPolicyApiDict,
)
from .predictive_scaling_predefined_scaling_metric import (
    PredictiveScalingPredefinedScalingMetric,
    PredictiveScalingPredefinedScalingMetricDict,
)
from .process_type import ProcessType, ProcessTypeDict
from .processes_type import ProcessesType, ProcessesTypeDict
from .put_account_setting_type import PutAccountSettingType, PutAccountSettingTypeDict
from .put_lifecycle_hook_type import PutLifecycleHookType, PutLifecycleHookTypeDict
from .put_notification_configuration_type import PutNotificationConfigurationType, PutNotificationConfigurationTypeDict
from .put_scaling_policy_type import PutScalingPolicyType, PutScalingPolicyTypeDict
from .put_scheduled_update_group_action_type import (
    PutScheduledUpdateGroupActionType,
    PutScheduledUpdateGroupActionTypeDict,
)
from .put_warm_pool_type import PutWarmPoolType, PutWarmPoolTypeDict
from .record_lifecycle_action_heartbeat_type import (
    RecordLifecycleActionHeartbeatType,
    RecordLifecycleActionHeartbeatTypeDict,
)
from .refresh_preferences import RefreshPreferences, RefreshPreferencesDict
from .resource_contention_fault import ResourceContentionFault, ResourceContentionFaultDict
from .resource_contention_fault_error import ResourceContentionFaultError, ResourceContentionFaultErrorDict
from .resource_in_use_fault import ResourceInUseFault, ResourceInUseFaultDict
from .resource_in_use_fault_error import ResourceInUseFaultError, ResourceInUseFaultErrorDict
from .retention_triggers import RetentionTriggers, RetentionTriggersDict
from .rollback_details import RollbackDetails, RollbackDetailsDict
from .rollback_instance_refresh_answer import RollbackInstanceRefreshAnswer, RollbackInstanceRefreshAnswerDict
from .rollback_instance_refresh_type import RollbackInstanceRefreshType, RollbackInstanceRefreshTypeDict
from .scaling_activity_in_progress_fault import ScalingActivityInProgressFault, ScalingActivityInProgressFaultDict
from .scaling_activity_in_progress_fault_error import (
    ScalingActivityInProgressFaultError,
    ScalingActivityInProgressFaultErrorDict,
)
from .scaling_instruction import ScalingInstruction, ScalingInstructionDict
from .scaling_plan import ScalingPlan, ScalingPlanDict
from .scaling_plan_resource import ScalingPlanResource, ScalingPlanResourceDict
from .scaling_policy import ScalingPolicy, ScalingPolicyDict
from .scaling_process_query import ScalingProcessQuery, ScalingProcessQueryDict
from .scheduled_actions_type import ScheduledActionsType, ScheduledActionsTypeDict
from .scheduled_update_group_action import ScheduledUpdateGroupAction, ScheduledUpdateGroupActionDict
from .scheduled_update_group_action_request import (
    ScheduledUpdateGroupActionRequest,
    ScheduledUpdateGroupActionRequestDict,
)
from .set_desired_capacity_type import SetDesiredCapacityType, SetDesiredCapacityTypeDict
from .set_instance_health_query import SetInstanceHealthQuery, SetInstanceHealthQueryDict
from .set_instance_protection_query import SetInstanceProtectionQuery, SetInstanceProtectionQueryDict
from .start_instance_refresh_answer import StartInstanceRefreshAnswer, StartInstanceRefreshAnswerDict
from .start_instance_refresh_type import StartInstanceRefreshType, StartInstanceRefreshTypeDict
from .step_adjustment import StepAdjustment, StepAdjustmentDict
from .suspended_process import SuspendedProcess, SuspendedProcessDict
from .tag_description import TagDescription, TagDescriptionDict
from .tag_filter import TagFilter, TagFilterDict
from .tag_model import TagModel, TagModelDict
from .tags_type import TagsType, TagsTypeDict
from .target_tracking_configuration import TargetTrackingConfiguration, TargetTrackingConfigurationDict
from .target_tracking_metric_data_query import TargetTrackingMetricDataQuery, TargetTrackingMetricDataQueryDict
from .target_tracking_metric_stat import TargetTrackingMetricStat, TargetTrackingMetricStatDict
from .terminate_instance_in_auto_scaling_group_type import (
    TerminateInstanceInAutoScalingGroupType,
    TerminateInstanceInAutoScalingGroupTypeDict,
)
from .total_local_storage_gb_request import TotalLocalStorageGbRequest, TotalLocalStorageGbRequestDict
from .traffic_source_identifier import TrafficSourceIdentifier, TrafficSourceIdentifierDict
from .traffic_source_state import TrafficSourceState, TrafficSourceStateDict
from .update_auto_scaling_group_type import UpdateAutoScalingGroupType, UpdateAutoScalingGroupTypeDict
from .update_scaling_plan_request import UpdateScalingPlanRequest, UpdateScalingPlanRequestDict
from .v_cpu_count_request import VCpuCountRequest, VCpuCountRequestDict
from .validation_exception import ValidationException, ValidationExceptionDict
from .validation_exception_error import ValidationExceptionError, ValidationExceptionErrorDict
from .warm_pool_configuration import WarmPoolConfiguration, WarmPoolConfigurationDict

__all__ = [
    "enums",
    "AcceleratorCountRequest",
    "AcceleratorCountRequestDict",
    "AcceleratorTotalMemoryMiBRequest",
    "AcceleratorTotalMemoryMiBRequestDict",
    "AccountSetting",
    "AccountSettingDict",
    "ActionAttachInstancesRequest",
    "ActionAttachInstancesRequestDict",
    "ActionAttachLoadBalancerTargetGroupsRequest",
    "ActionAttachLoadBalancerTargetGroupsRequestDict",
    "ActionAttachLoadBalancersRequest",
    "ActionAttachLoadBalancersRequestDict",
    "ActionAttachTrafficSourcesRequest",
    "ActionAttachTrafficSourcesRequestDict",
    "ActionBatchDeleteScheduledActionRequest",
    "ActionBatchDeleteScheduledActionRequestDict",
    "ActionBatchPutScheduledUpdateGroupActionRequest",
    "ActionBatchPutScheduledUpdateGroupActionRequestDict",
    "ActionCancelInstanceRefreshRequest",
    "ActionCancelInstanceRefreshRequestDict",
    "ActionCompleteLifecycleActionRequest",
    "ActionCompleteLifecycleActionRequestDict",
    "ActionCreateAutoScalingGroupRequest",
    "ActionCreateAutoScalingGroupRequestDict",
    "ActionCreateLaunchConfigurationRequest",
    "ActionCreateLaunchConfigurationRequestDict",
    "ActionCreateOrUpdateTagsRequest",
    "ActionCreateOrUpdateTagsRequestDict",
    "ActionDeleteAutoScalingGroupRequest",
    "ActionDeleteAutoScalingGroupRequestDict",
    "ActionDeleteLaunchConfigurationRequest",
    "ActionDeleteLaunchConfigurationRequestDict",
    "ActionDeleteLifecycleHookRequest",
    "ActionDeleteLifecycleHookRequestDict",
    "ActionDeleteNotificationConfigurationRequest",
    "ActionDeleteNotificationConfigurationRequestDict",
    "ActionDeletePolicyRequest",
    "ActionDeletePolicyRequestDict",
    "ActionDeleteScheduledActionRequest",
    "ActionDeleteScheduledActionRequestDict",
    "ActionDeleteTagsRequest",
    "ActionDeleteTagsRequestDict",
    "ActionDeleteWarmPoolRequest",
    "ActionDeleteWarmPoolRequestDict",
    "ActionDescribeAccountLimitsRequest",
    "ActionDescribeAccountLimitsRequestDict",
    "ActionDescribeAccountSettingsRequest",
    "ActionDescribeAccountSettingsRequestDict",
    "ActionDescribeAdjustmentTypesRequest",
    "ActionDescribeAdjustmentTypesRequestDict",
    "ActionDescribeAutoScalingGroupsRequest",
    "ActionDescribeAutoScalingGroupsRequestDict",
    "ActionDescribeAutoScalingInstancesRequest",
    "ActionDescribeAutoScalingInstancesRequestDict",
    "ActionDescribeAutoScalingNotificationTypesRequest",
    "ActionDescribeAutoScalingNotificationTypesRequestDict",
    "ActionDescribeInstanceRefreshesRequest",
    "ActionDescribeInstanceRefreshesRequestDict",
    "ActionDescribeLaunchConfigurationsRequest",
    "ActionDescribeLaunchConfigurationsRequestDict",
    "ActionDescribeLifecycleHookTypesRequest",
    "ActionDescribeLifecycleHookTypesRequestDict",
    "ActionDescribeLifecycleHooksRequest",
    "ActionDescribeLifecycleHooksRequestDict",
    "ActionDescribeLoadBalancerTargetGroupsRequest",
    "ActionDescribeLoadBalancerTargetGroupsRequestDict",
    "ActionDescribeLoadBalancersRequest",
    "ActionDescribeLoadBalancersRequestDict",
    "ActionDescribeMetricCollectionTypesRequest",
    "ActionDescribeMetricCollectionTypesRequestDict",
    "ActionDescribeNotificationConfigurationsRequest",
    "ActionDescribeNotificationConfigurationsRequestDict",
    "ActionDescribePoliciesRequest",
    "ActionDescribePoliciesRequestDict",
    "ActionDescribeScalingActivitiesRequest",
    "ActionDescribeScalingActivitiesRequestDict",
    "ActionDescribeScalingProcessTypesRequest",
    "ActionDescribeScalingProcessTypesRequestDict",
    "ActionDescribeScheduledActionsRequest",
    "ActionDescribeScheduledActionsRequestDict",
    "ActionDescribeTagsRequest",
    "ActionDescribeTagsRequestDict",
    "ActionDescribeTerminationPolicyTypesRequest",
    "ActionDescribeTerminationPolicyTypesRequestDict",
    "ActionDescribeTrafficSourcesRequest",
    "ActionDescribeTrafficSourcesRequestDict",
    "ActionDescribeWarmPoolRequest",
    "ActionDescribeWarmPoolRequestDict",
    "ActionDetachInstancesRequest",
    "ActionDetachInstancesRequestDict",
    "ActionDetachLoadBalancerTargetGroupsRequest",
    "ActionDetachLoadBalancerTargetGroupsRequestDict",
    "ActionDetachLoadBalancersRequest",
    "ActionDetachLoadBalancersRequestDict",
    "ActionDetachTrafficSourcesRequest",
    "ActionDetachTrafficSourcesRequestDict",
    "ActionDisableMetricsCollectionRequest",
    "ActionDisableMetricsCollectionRequestDict",
    "ActionEnableMetricsCollectionRequest",
    "ActionEnableMetricsCollectionRequestDict",
    "ActionEnterStandbyRequest",
    "ActionEnterStandbyRequestDict",
    "ActionExecutePolicyRequest",
    "ActionExecutePolicyRequestDict",
    "ActionExitStandbyRequest",
    "ActionExitStandbyRequestDict",
    "ActionGetPredictiveScalingForecastRequest",
    "ActionGetPredictiveScalingForecastRequestDict",
    "ActionLaunchInstancesRequest",
    "ActionLaunchInstancesRequestDict",
    "ActionPutAccountSettingRequest",
    "ActionPutAccountSettingRequestDict",
    "ActionPutLifecycleHookRequest",
    "ActionPutLifecycleHookRequestDict",
    "ActionPutNotificationConfigurationRequest",
    "ActionPutNotificationConfigurationRequestDict",
    "ActionPutScalingPolicyRequest",
    "ActionPutScalingPolicyRequestDict",
    "ActionPutScheduledUpdateGroupActionRequest",
    "ActionPutScheduledUpdateGroupActionRequestDict",
    "ActionPutWarmPoolRequest",
    "ActionPutWarmPoolRequestDict",
    "ActionRecordLifecycleActionHeartbeatRequest",
    "ActionRecordLifecycleActionHeartbeatRequestDict",
    "ActionResumeProcessesRequest",
    "ActionResumeProcessesRequestDict",
    "ActionRollbackInstanceRefreshRequest",
    "ActionRollbackInstanceRefreshRequestDict",
    "ActionSetDesiredCapacityRequest",
    "ActionSetDesiredCapacityRequestDict",
    "ActionSetInstanceHealthRequest",
    "ActionSetInstanceHealthRequestDict",
    "ActionSetInstanceProtectionRequest",
    "ActionSetInstanceProtectionRequestDict",
    "ActionStartInstanceRefreshRequest",
    "ActionStartInstanceRefreshRequestDict",
    "ActionSuspendProcessesRequest",
    "ActionSuspendProcessesRequestDict",
    "ActionTerminateInstanceInAutoScalingGroupRequest",
    "ActionTerminateInstanceInAutoScalingGroupRequestDict",
    "ActionUpdateAutoScalingGroupRequest",
    "ActionUpdateAutoScalingGroupRequestDict",
    "ActiveInstanceRefreshNotFoundFault",
    "ActiveInstanceRefreshNotFoundFaultDict",
    "ActiveInstanceRefreshNotFoundFaultError",
    "ActiveInstanceRefreshNotFoundFaultErrorDict",
    "ActivitiesType",
    "ActivitiesTypeDict",
    "Activity",
    "ActivityDict",
    "ActivityType",
    "ActivityTypeDict",
    "AdjustmentType",
    "AdjustmentTypeDict",
    "Alarm",
    "AlarmDict",
    "AlarmSpecification",
    "AlarmSpecificationDict",
    "AlreadyExistsFault",
    "AlreadyExistsFaultDict",
    "AlreadyExistsFaultError",
    "AlreadyExistsFaultErrorDict",
    "ApplicationSource",
    "ApplicationSourceDict",
    "AttachInstancesQuery",
    "AttachInstancesQueryDict",
    "AttachLoadBalancerTargetGroupsType",
    "AttachLoadBalancerTargetGroupsTypeDict",
    "AttachLoadBalancersType",
    "AttachLoadBalancersTypeDict",
    "AttachTrafficSourcesType",
    "AttachTrafficSourcesTypeDict",
    "AutoScalingGroup",
    "AutoScalingGroupDict",
    "AutoScalingGroupNamesType",
    "AutoScalingGroupNamesTypeDict",
    "AutoScalingGroupsType",
    "AutoScalingGroupsTypeDict",
    "AutoScalingInstanceDetails",
    "AutoScalingInstanceDetailsDict",
    "AutoScalingInstancesType",
    "AutoScalingInstancesTypeDict",
    "AutoscalingPlansScalingPolicy",
    "AutoscalingPlansScalingPolicyDict",
    "AutoscalingPlansTargetTrackingConfiguration",
    "AutoscalingPlansTargetTrackingConfigurationDict",
    "AvailabilityZoneDistribution",
    "AvailabilityZoneDistributionDict",
    "AvailabilityZoneImpairmentPolicy",
    "AvailabilityZoneImpairmentPolicyDict",
    "BaselineEbsBandwidthMbpsRequest",
    "BaselineEbsBandwidthMbpsRequestDict",
    "BaselinePerformanceFactorsRequest",
    "BaselinePerformanceFactorsRequestDict",
    "BatchDeleteScheduledActionAnswer",
    "BatchDeleteScheduledActionAnswerDict",
    "BatchDeleteScheduledActionType",
    "BatchDeleteScheduledActionTypeDict",
    "BatchPutScheduledUpdateGroupActionAnswer",
    "BatchPutScheduledUpdateGroupActionAnswerDict",
    "BatchPutScheduledUpdateGroupActionType",
    "BatchPutScheduledUpdateGroupActionTypeDict",
    "BlockDeviceMapping",
    "BlockDeviceMappingDict",
    "CancelInstanceRefreshAnswer",
    "CancelInstanceRefreshAnswerDict",
    "CancelInstanceRefreshType",
    "CancelInstanceRefreshTypeDict",
    "CapacityForecast",
    "CapacityForecastDict",
    "CapacityReservationSpecification",
    "CapacityReservationSpecificationDict",
    "CapacityReservationTarget",
    "CapacityReservationTargetDict",
    "CompleteLifecycleActionType",
    "CompleteLifecycleActionTypeDict",
    "ConcurrentUpdateException",
    "ConcurrentUpdateExceptionDict",
    "ConcurrentUpdateExceptionError",
    "ConcurrentUpdateExceptionErrorDict",
    "CpuPerformanceFactorRequest",
    "CpuPerformanceFactorRequestDict",
    "CreateAutoScalingGroupType",
    "CreateAutoScalingGroupTypeDict",
    "CreateLaunchConfigurationType",
    "CreateLaunchConfigurationTypeDict",
    "CreateOrUpdateTagsType",
    "CreateOrUpdateTagsTypeDict",
    "CreateScalingPlanRequest",
    "CreateScalingPlanRequestDict",
    "CreateScalingPlanResponse",
    "CreateScalingPlanResponseDict",
    "CustomizedLoadMetricSpecification",
    "CustomizedLoadMetricSpecificationDict",
    "CustomizedMetricSpecification",
    "CustomizedMetricSpecificationDict",
    "CustomizedScalingMetricSpecification",
    "CustomizedScalingMetricSpecificationDict",
    "Datapoint",
    "DatapointDict",
    "DeleteAutoScalingGroupType",
    "DeleteAutoScalingGroupTypeDict",
    "DeleteLifecycleHookType",
    "DeleteLifecycleHookTypeDict",
    "DeleteNotificationConfigurationType",
    "DeleteNotificationConfigurationTypeDict",
    "DeletePolicyType",
    "DeletePolicyTypeDict",
    "DeleteScalingPlanRequest",
    "DeleteScalingPlanRequestDict",
    "DeleteScheduledActionType",
    "DeleteScheduledActionTypeDict",
    "DeleteTagsType",
    "DeleteTagsTypeDict",
    "DeleteWarmPoolType",
    "DeleteWarmPoolTypeDict",
    "DescribeAccountLimitsAnswer",
    "DescribeAccountLimitsAnswerDict",
    "DescribeAccountSettingsAnswer",
    "DescribeAccountSettingsAnswerDict",
    "DescribeAccountSettingsType",
    "DescribeAccountSettingsTypeDict",
    "DescribeAdjustmentTypesAnswer",
    "DescribeAdjustmentTypesAnswerDict",
    "DescribeAutoScalingInstancesType",
    "DescribeAutoScalingInstancesTypeDict",
    "DescribeAutoScalingNotificationTypesAnswer",
    "DescribeAutoScalingNotificationTypesAnswerDict",
    "DescribeInstanceRefreshesAnswer",
    "DescribeInstanceRefreshesAnswerDict",
    "DescribeInstanceRefreshesType",
    "DescribeInstanceRefreshesTypeDict",
    "DescribeLifecycleHookTypesAnswer",
    "DescribeLifecycleHookTypesAnswerDict",
    "DescribeLifecycleHooksAnswer",
    "DescribeLifecycleHooksAnswerDict",
    "DescribeLifecycleHooksType",
    "DescribeLifecycleHooksTypeDict",
    "DescribeLoadBalancerTargetGroupsRequest",
    "DescribeLoadBalancerTargetGroupsRequestDict",
    "DescribeLoadBalancerTargetGroupsResponse",
    "DescribeLoadBalancerTargetGroupsResponseDict",
    "DescribeLoadBalancersRequest",
    "DescribeLoadBalancersRequestDict",
    "DescribeLoadBalancersResponse",
    "DescribeLoadBalancersResponseDict",
    "DescribeMetricCollectionTypesAnswer",
    "DescribeMetricCollectionTypesAnswerDict",
    "DescribeNotificationConfigurationsAnswer",
    "DescribeNotificationConfigurationsAnswerDict",
    "DescribeNotificationConfigurationsType",
    "DescribeNotificationConfigurationsTypeDict",
    "DescribePoliciesType",
    "DescribePoliciesTypeDict",
    "DescribeScalingActivitiesType",
    "DescribeScalingActivitiesTypeDict",
    "DescribeScalingPlanResourcesRequest",
    "DescribeScalingPlanResourcesRequestDict",
    "DescribeScalingPlanResourcesResponse",
    "DescribeScalingPlanResourcesResponseDict",
    "DescribeScalingPlansRequest",
    "DescribeScalingPlansRequestDict",
    "DescribeScalingPlansResponse",
    "DescribeScalingPlansResponseDict",
    "DescribeScheduledActionsType",
    "DescribeScheduledActionsTypeDict",
    "DescribeTagsType",
    "DescribeTagsTypeDict",
    "DescribeTerminationPolicyTypesAnswer",
    "DescribeTerminationPolicyTypesAnswerDict",
    "DescribeTrafficSourcesRequest",
    "DescribeTrafficSourcesRequestDict",
    "DescribeTrafficSourcesResponse",
    "DescribeTrafficSourcesResponseDict",
    "DescribeWarmPoolAnswer",
    "DescribeWarmPoolAnswerDict",
    "DescribeWarmPoolType",
    "DescribeWarmPoolTypeDict",
    "DesiredConfiguration",
    "DesiredConfigurationDict",
    "DetachInstancesAnswer",
    "DetachInstancesAnswerDict",
    "DetachInstancesQuery",
    "DetachInstancesQueryDict",
    "DetachLoadBalancerTargetGroupsType",
    "DetachLoadBalancerTargetGroupsTypeDict",
    "DetachLoadBalancersType",
    "DetachLoadBalancersTypeDict",
    "DetachTrafficSourcesType",
    "DetachTrafficSourcesTypeDict",
    "DisableMetricsCollectionQuery",
    "DisableMetricsCollectionQueryDict",
    "DistributionSegment",
    "DistributionSegmentDict",
    "Ebs",
    "EbsDict",
    "EnableMetricsCollectionQuery",
    "EnableMetricsCollectionQueryDict",
    "EnabledMetric",
    "EnabledMetricDict",
    "EnterStandbyAnswer",
    "EnterStandbyAnswerDict",
    "EnterStandbyQuery",
    "EnterStandbyQueryDict",
    "ExecutePolicyType",
    "ExecutePolicyTypeDict",
    "ExitStandbyAnswer",
    "ExitStandbyAnswerDict",
    "ExitStandbyQuery",
    "ExitStandbyQueryDict",
    "FailedScheduledUpdateGroupActionRequest",
    "FailedScheduledUpdateGroupActionRequestDict",
    "Filter",
    "FilterDict",
    "GetPredictiveScalingForecastAnswer",
    "GetPredictiveScalingForecastAnswerDict",
    "GetPredictiveScalingForecastType",
    "GetPredictiveScalingForecastTypeDict",
    "GetScalingPlanResourceForecastDataRequest",
    "GetScalingPlanResourceForecastDataRequestDict",
    "GetScalingPlanResourceForecastDataResponse",
    "GetScalingPlanResourceForecastDataResponseDict",
    "IdempotentCallInProgressFault",
    "IdempotentCallInProgressFaultDict",
    "IdempotentCallInProgressFaultError",
    "IdempotentCallInProgressFaultErrorDict",
    "IdempotentParameterMismatchError",
    "IdempotentParameterMismatchErrorDict",
    "IdempotentParameterMismatchErrorError",
    "IdempotentParameterMismatchErrorErrorDict",
    "Instance",
    "InstanceCollection",
    "InstanceCollectionDict",
    "InstanceDict",
    "InstanceLifecyclePolicy",
    "InstanceLifecyclePolicyDict",
    "InstanceMaintenancePolicy",
    "InstanceMaintenancePolicyDict",
    "InstanceMetadataOptions",
    "InstanceMetadataOptionsDict",
    "InstanceMonitoring",
    "InstanceMonitoringDict",
    "InstanceRefresh",
    "InstanceRefreshDict",
    "InstanceRefreshInProgressFault",
    "InstanceRefreshInProgressFaultDict",
    "InstanceRefreshInProgressFaultError",
    "InstanceRefreshInProgressFaultErrorDict",
    "InstanceRefreshLivePoolProgress",
    "InstanceRefreshLivePoolProgressDict",
    "InstanceRefreshProgressDetails",
    "InstanceRefreshProgressDetailsDict",
    "InstanceRefreshWarmPoolProgress",
    "InstanceRefreshWarmPoolProgressDict",
    "InstanceRequirements",
    "InstanceRequirementsDict",
    "InstanceReusePolicy",
    "InstanceReusePolicyDict",
    "InstancesDistribution",
    "InstancesDistributionDict",
    "InternalServiceException",
    "InternalServiceExceptionDict",
    "InternalServiceExceptionError",
    "InternalServiceExceptionErrorDict",
    "InvalidNextToken",
    "InvalidNextTokenDict",
    "InvalidNextTokenError",
    "InvalidNextTokenErrorDict",
    "InvalidNextTokenException",
    "InvalidNextTokenExceptionDict",
    "InvalidNextTokenExceptionError",
    "InvalidNextTokenExceptionErrorDict",
    "LaunchConfiguration",
    "LaunchConfigurationDict",
    "LaunchConfigurationNameType",
    "LaunchConfigurationNameTypeDict",
    "LaunchConfigurationNamesType",
    "LaunchConfigurationNamesTypeDict",
    "LaunchConfigurationsType",
    "LaunchConfigurationsTypeDict",
    "LaunchInstancesError",
    "LaunchInstancesErrorDict",
    "LaunchInstancesRequest",
    "LaunchInstancesRequestDict",
    "LaunchInstancesResult",
    "LaunchInstancesResultDict",
    "LaunchTemplate",
    "LaunchTemplateDict",
    "LaunchTemplateOverrides",
    "LaunchTemplateOverridesDict",
    "LaunchTemplateSpecification",
    "LaunchTemplateSpecificationDict",
    "LifecycleHook",
    "LifecycleHookDict",
    "LifecycleHookSpecification",
    "LifecycleHookSpecificationDict",
    "LimitExceededException",
    "LimitExceededExceptionDict",
    "LimitExceededExceptionError",
    "LimitExceededExceptionErrorDict",
    "LimitExceededFault",
    "LimitExceededFaultDict",
    "LimitExceededFaultError",
    "LimitExceededFaultErrorDict",
    "LoadBalancerState",
    "LoadBalancerStateDict",
    "LoadBalancerTargetGroupState",
    "LoadBalancerTargetGroupStateDict",
    "LoadForecast",
    "LoadForecastDict",
    "MemoryGiBPerVCpuRequest",
    "MemoryGiBPerVCpuRequestDict",
    "MemoryMiBRequest",
    "MemoryMiBRequestDict",
    "Metric",
    "MetricCollectionType",
    "MetricCollectionTypeDict",
    "MetricDataQuery",
    "MetricDataQueryDict",
    "MetricDict",
    "MetricDimension",
    "MetricDimensionDict",
    "MetricGranularityType",
    "MetricGranularityTypeDict",
    "MetricStat",
    "MetricStatDict",
    "MixedInstancesPolicy",
    "MixedInstancesPolicyDict",
    "NetworkBandwidthGbpsRequest",
    "NetworkBandwidthGbpsRequestDict",
    "NetworkInterfaceCountRequest",
    "NetworkInterfaceCountRequestDict",
    "NotificationConfiguration",
    "NotificationConfigurationDict",
    "ObjectNotFoundException",
    "ObjectNotFoundExceptionDict",
    "ObjectNotFoundExceptionError",
    "ObjectNotFoundExceptionErrorDict",
    "Operator",
    "OperatorDict",
    "PerformanceFactorReferenceRequest",
    "PerformanceFactorReferenceRequestDict",
    "PoliciesType",
    "PoliciesTypeDict",
    "PolicyArnType",
    "PolicyArnTypeDict",
    "PredefinedLoadMetricSpecification",
    "PredefinedLoadMetricSpecificationDict",
    "PredefinedMetricSpecification",
    "PredefinedMetricSpecificationDict",
    "PredefinedScalingMetricSpecification",
    "PredefinedScalingMetricSpecificationDict",
    "PredictiveScalingConfiguration",
    "PredictiveScalingConfigurationDict",
    "PredictiveScalingCustomizedCapacityMetric",
    "PredictiveScalingCustomizedCapacityMetricDict",
    "PredictiveScalingCustomizedLoadMetric",
    "PredictiveScalingCustomizedLoadMetricDict",
    "PredictiveScalingCustomizedScalingMetric",
    "PredictiveScalingCustomizedScalingMetricDict",
    "PredictiveScalingMetricSpecification",
    "PredictiveScalingMetricSpecificationDict",
    "PredictiveScalingPredefinedLoadMetric",
    "PredictiveScalingPredefinedLoadMetricDict",
    "PredictiveScalingPredefinedMetricPair",
    "PredictiveScalingPredefinedMetricPairAutoScalingPolicyApi",
    "PredictiveScalingPredefinedMetricPairAutoScalingPolicyApiDict",
    "PredictiveScalingPredefinedMetricPairDict",
    "PredictiveScalingPredefinedScalingMetric",
    "PredictiveScalingPredefinedScalingMetricDict",
    "ProcessType",
    "ProcessTypeDict",
    "ProcessesType",
    "ProcessesTypeDict",
    "PutAccountSettingType",
    "PutAccountSettingTypeDict",
    "PutLifecycleHookType",
    "PutLifecycleHookTypeDict",
    "PutNotificationConfigurationType",
    "PutNotificationConfigurationTypeDict",
    "PutScalingPolicyType",
    "PutScalingPolicyTypeDict",
    "PutScheduledUpdateGroupActionType",
    "PutScheduledUpdateGroupActionTypeDict",
    "PutWarmPoolType",
    "PutWarmPoolTypeDict",
    "RecordLifecycleActionHeartbeatType",
    "RecordLifecycleActionHeartbeatTypeDict",
    "RefreshPreferences",
    "RefreshPreferencesDict",
    "ResourceContentionFault",
    "ResourceContentionFaultDict",
    "ResourceContentionFaultError",
    "ResourceContentionFaultErrorDict",
    "ResourceInUseFault",
    "ResourceInUseFaultDict",
    "ResourceInUseFaultError",
    "ResourceInUseFaultErrorDict",
    "RetentionTriggers",
    "RetentionTriggersDict",
    "RollbackDetails",
    "RollbackDetailsDict",
    "RollbackInstanceRefreshAnswer",
    "RollbackInstanceRefreshAnswerDict",
    "RollbackInstanceRefreshType",
    "RollbackInstanceRefreshTypeDict",
    "ScalingActivityInProgressFault",
    "ScalingActivityInProgressFaultDict",
    "ScalingActivityInProgressFaultError",
    "ScalingActivityInProgressFaultErrorDict",
    "ScalingInstruction",
    "ScalingInstructionDict",
    "ScalingPlan",
    "ScalingPlanDict",
    "ScalingPlanResource",
    "ScalingPlanResourceDict",
    "ScalingPolicy",
    "ScalingPolicyDict",
    "ScalingProcessQuery",
    "ScalingProcessQueryDict",
    "ScheduledActionsType",
    "ScheduledActionsTypeDict",
    "ScheduledUpdateGroupAction",
    "ScheduledUpdateGroupActionDict",
    "ScheduledUpdateGroupActionRequest",
    "ScheduledUpdateGroupActionRequestDict",
    "SetDesiredCapacityType",
    "SetDesiredCapacityTypeDict",
    "SetInstanceHealthQuery",
    "SetInstanceHealthQueryDict",
    "SetInstanceProtectionQuery",
    "SetInstanceProtectionQueryDict",
    "StartInstanceRefreshAnswer",
    "StartInstanceRefreshAnswerDict",
    "StartInstanceRefreshType",
    "StartInstanceRefreshTypeDict",
    "StepAdjustment",
    "StepAdjustmentDict",
    "SuspendedProcess",
    "SuspendedProcessDict",
    "TagDescription",
    "TagDescriptionDict",
    "TagFilter",
    "TagFilterDict",
    "TagModel",
    "TagModelDict",
    "TagsType",
    "TagsTypeDict",
    "TargetTrackingConfiguration",
    "TargetTrackingConfigurationDict",
    "TargetTrackingMetricDataQuery",
    "TargetTrackingMetricDataQueryDict",
    "TargetTrackingMetricStat",
    "TargetTrackingMetricStatDict",
    "TerminateInstanceInAutoScalingGroupType",
    "TerminateInstanceInAutoScalingGroupTypeDict",
    "TotalLocalStorageGbRequest",
    "TotalLocalStorageGbRequestDict",
    "TrafficSourceIdentifier",
    "TrafficSourceIdentifierDict",
    "TrafficSourceState",
    "TrafficSourceStateDict",
    "UpdateAutoScalingGroupType",
    "UpdateAutoScalingGroupTypeDict",
    "UpdateScalingPlanRequest",
    "UpdateScalingPlanRequestDict",
    "VCpuCountRequest",
    "VCpuCountRequestDict",
    "ValidationException",
    "ValidationExceptionDict",
    "ValidationExceptionError",
    "ValidationExceptionErrorDict",
    "WarmPoolConfiguration",
    "WarmPoolConfigurationDict",
]
