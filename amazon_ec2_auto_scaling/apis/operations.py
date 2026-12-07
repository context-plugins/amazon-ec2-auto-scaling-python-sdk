from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.attach_instances_error import AttachInstancesErrorBody, attach_instances_error_mapper
from ..errors.batch_put_scheduled_update_group_action_error import (
    BatchPutScheduledUpdateGroupActionErrorBody,
    batch_put_scheduled_update_group_action_error_mapper,
)
from ..errors.cancel_instance_refresh_error import CancelInstanceRefreshErrorBody, cancel_instance_refresh_error_mapper
from ..errors.complete_lifecycle_action_error import (
    CompleteLifecycleActionErrorBody,
    complete_lifecycle_action_error_mapper,
)
from ..errors.create_or_update_tags_error import CreateOrUpdateTagsErrorBody, create_or_update_tags_error_mapper
from ..errors.delete_tags_error import DeleteTagsErrorBody, delete_tags_error_mapper
from ..errors.describe_account_limits_error import DescribeAccountLimitsErrorBody, describe_account_limits_error_mapper
from ..errors.describe_account_settings_error import (
    DescribeAccountSettingsErrorBody,
    describe_account_settings_error_mapper,
)
from ..errors.describe_adjustment_types_error import (
    DescribeAdjustmentTypesErrorBody,
    describe_adjustment_types_error_mapper,
)
from ..errors.describe_auto_scaling_instances_error import (
    DescribeAutoScalingInstancesErrorBody,
    describe_auto_scaling_instances_error_mapper,
)
from ..errors.describe_auto_scaling_notification_types_error import (
    DescribeAutoScalingNotificationTypesErrorBody,
    describe_auto_scaling_notification_types_error_mapper,
)
from ..errors.describe_instance_refreshes_error import (
    DescribeInstanceRefreshesErrorBody,
    describe_instance_refreshes_error_mapper,
)
from ..errors.describe_lifecycle_hook_types_error import (
    DescribeLifecycleHookTypesErrorBody,
    describe_lifecycle_hook_types_error_mapper,
)
from ..errors.describe_metric_collection_types_error import (
    DescribeMetricCollectionTypesErrorBody,
    describe_metric_collection_types_error_mapper,
)
from ..errors.describe_scaling_activities_error import (
    DescribeScalingActivitiesErrorBody,
    describe_scaling_activities_error_mapper,
)
from ..errors.describe_scaling_plan_resources_error import (
    DescribeScalingPlanResourcesErrorBody,
    describe_scaling_plan_resources_error_mapper,
)
from ..errors.describe_scaling_process_types_error import (
    DescribeScalingProcessTypesErrorBody,
    describe_scaling_process_types_error_mapper,
)
from ..errors.describe_tags_error import DescribeTagsErrorBody, describe_tags_error_mapper
from ..errors.describe_termination_policy_types_error import (
    DescribeTerminationPolicyTypesErrorBody,
    describe_termination_policy_types_error_mapper,
)
from ..errors.detach_instances_error import DetachInstancesErrorBody, detach_instances_error_mapper
from ..errors.disable_metrics_collection_error import (
    DisableMetricsCollectionErrorBody,
    disable_metrics_collection_error_mapper,
)
from ..errors.enable_metrics_collection_error import (
    EnableMetricsCollectionErrorBody,
    enable_metrics_collection_error_mapper,
)
from ..errors.enter_standby_error import EnterStandbyErrorBody, enter_standby_error_mapper
from ..errors.exit_standby_error import ExitStandbyErrorBody, exit_standby_error_mapper
from ..errors.get_predictive_scaling_forecast_error import (
    GetPredictiveScalingForecastErrorBody,
    get_predictive_scaling_forecast_error_mapper,
)
from ..errors.get_scaling_plan_resource_forecast_data_error import (
    GetScalingPlanResourceForecastDataErrorBody,
    get_scaling_plan_resource_forecast_data_error_mapper,
)
from ..errors.launch_instances_error import LaunchInstancesErrorBody, launch_instances_error_mapper
from ..errors.put_scaling_policy_error import PutScalingPolicyErrorBody, put_scaling_policy_error_mapper
from ..errors.put_scheduled_update_group_action_error import (
    PutScheduledUpdateGroupActionErrorBody,
    put_scheduled_update_group_action_error_mapper,
)
from ..errors.record_lifecycle_action_heartbeat_error import (
    RecordLifecycleActionHeartbeatErrorBody,
    record_lifecycle_action_heartbeat_error_mapper,
)
from ..errors.resume_processes_error import ResumeProcessesErrorBody, resume_processes_error_mapper
from ..errors.rollback_instance_refresh_error import (
    RollbackInstanceRefreshErrorBody,
    rollback_instance_refresh_error_mapper,
)
from ..errors.set_desired_capacity_error import SetDesiredCapacityErrorBody, set_desired_capacity_error_mapper
from ..errors.set_instance_health_error import SetInstanceHealthErrorBody, set_instance_health_error_mapper
from ..errors.set_instance_protection_error import SetInstanceProtectionErrorBody, set_instance_protection_error_mapper
from ..errors.start_instance_refresh_error import StartInstanceRefreshErrorBody, start_instance_refresh_error_mapper
from ..errors.suspend_processes_error import SuspendProcessesErrorBody, suspend_processes_error_mapper
from ..errors.terminate_instance_in_auto_scaling_group_error import (
    TerminateInstanceInAutoScalingGroupErrorBody,
    terminate_instance_in_auto_scaling_group_error_mapper,
)
from ..models.action_attach_instances_request import ActionAttachInstancesRequest, ActionAttachInstancesRequestDict
from ..models.action_batch_put_scheduled_update_group_action_request import (
    ActionBatchPutScheduledUpdateGroupActionRequest,
    ActionBatchPutScheduledUpdateGroupActionRequestDict,
)
from ..models.action_cancel_instance_refresh_request import (
    ActionCancelInstanceRefreshRequest,
    ActionCancelInstanceRefreshRequestDict,
)
from ..models.action_complete_lifecycle_action_request import (
    ActionCompleteLifecycleActionRequest,
    ActionCompleteLifecycleActionRequestDict,
)
from ..models.action_create_or_update_tags_request import (
    ActionCreateOrUpdateTagsRequest,
    ActionCreateOrUpdateTagsRequestDict,
)
from ..models.action_delete_tags_request import ActionDeleteTagsRequest, ActionDeleteTagsRequestDict
from ..models.action_describe_account_limits_request import (
    ActionDescribeAccountLimitsRequest,
    ActionDescribeAccountLimitsRequestDict,
)
from ..models.action_describe_account_settings_request import (
    ActionDescribeAccountSettingsRequest,
    ActionDescribeAccountSettingsRequestDict,
)
from ..models.action_describe_adjustment_types_request import (
    ActionDescribeAdjustmentTypesRequest,
    ActionDescribeAdjustmentTypesRequestDict,
)
from ..models.action_describe_auto_scaling_instances_request import (
    ActionDescribeAutoScalingInstancesRequest,
    ActionDescribeAutoScalingInstancesRequestDict,
)
from ..models.action_describe_auto_scaling_notification_types_request import (
    ActionDescribeAutoScalingNotificationTypesRequest,
    ActionDescribeAutoScalingNotificationTypesRequestDict,
)
from ..models.action_describe_instance_refreshes_request import (
    ActionDescribeInstanceRefreshesRequest,
    ActionDescribeInstanceRefreshesRequestDict,
)
from ..models.action_describe_lifecycle_hook_types_request import (
    ActionDescribeLifecycleHookTypesRequest,
    ActionDescribeLifecycleHookTypesRequestDict,
)
from ..models.action_describe_metric_collection_types_request import (
    ActionDescribeMetricCollectionTypesRequest,
    ActionDescribeMetricCollectionTypesRequestDict,
)
from ..models.action_describe_scaling_activities_request import (
    ActionDescribeScalingActivitiesRequest,
    ActionDescribeScalingActivitiesRequestDict,
)
from ..models.action_describe_scaling_process_types_request import (
    ActionDescribeScalingProcessTypesRequest,
    ActionDescribeScalingProcessTypesRequestDict,
)
from ..models.action_describe_tags_request import ActionDescribeTagsRequest, ActionDescribeTagsRequestDict
from ..models.action_describe_termination_policy_types_request import (
    ActionDescribeTerminationPolicyTypesRequest,
    ActionDescribeTerminationPolicyTypesRequestDict,
)
from ..models.action_detach_instances_request import ActionDetachInstancesRequest, ActionDetachInstancesRequestDict
from ..models.action_disable_metrics_collection_request import (
    ActionDisableMetricsCollectionRequest,
    ActionDisableMetricsCollectionRequestDict,
)
from ..models.action_enable_metrics_collection_request import (
    ActionEnableMetricsCollectionRequest,
    ActionEnableMetricsCollectionRequestDict,
)
from ..models.action_enter_standby_request import ActionEnterStandbyRequest, ActionEnterStandbyRequestDict
from ..models.action_exit_standby_request import ActionExitStandbyRequest, ActionExitStandbyRequestDict
from ..models.action_get_predictive_scaling_forecast_request import (
    ActionGetPredictiveScalingForecastRequest,
    ActionGetPredictiveScalingForecastRequestDict,
)
from ..models.action_launch_instances_request import ActionLaunchInstancesRequest, ActionLaunchInstancesRequestDict
from ..models.action_put_account_setting_request import (
    ActionPutAccountSettingRequest,
    ActionPutAccountSettingRequestDict,
)
from ..models.action_put_scaling_policy_request import ActionPutScalingPolicyRequest, ActionPutScalingPolicyRequestDict
from ..models.action_put_scheduled_update_group_action_request import (
    ActionPutScheduledUpdateGroupActionRequest,
    ActionPutScheduledUpdateGroupActionRequestDict,
)
from ..models.action_record_lifecycle_action_heartbeat_request import (
    ActionRecordLifecycleActionHeartbeatRequest,
    ActionRecordLifecycleActionHeartbeatRequestDict,
)
from ..models.action_resume_processes_request import ActionResumeProcessesRequest, ActionResumeProcessesRequestDict
from ..models.action_rollback_instance_refresh_request import (
    ActionRollbackInstanceRefreshRequest,
    ActionRollbackInstanceRefreshRequestDict,
)
from ..models.action_set_desired_capacity_request import (
    ActionSetDesiredCapacityRequest,
    ActionSetDesiredCapacityRequestDict,
)
from ..models.action_set_instance_health_request import (
    ActionSetInstanceHealthRequest,
    ActionSetInstanceHealthRequestDict,
)
from ..models.action_set_instance_protection_request import (
    ActionSetInstanceProtectionRequest,
    ActionSetInstanceProtectionRequestDict,
)
from ..models.action_start_instance_refresh_request import (
    ActionStartInstanceRefreshRequest,
    ActionStartInstanceRefreshRequestDict,
)
from ..models.action_suspend_processes_request import ActionSuspendProcessesRequest, ActionSuspendProcessesRequestDict
from ..models.action_terminate_instance_in_auto_scaling_group_request import (
    ActionTerminateInstanceInAutoScalingGroupRequest,
    ActionTerminateInstanceInAutoScalingGroupRequestDict,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_get_scaling_plan_resource_forecast_data import (
    XAmzTargetGetScalingPlanResourceForecastDataOrStr,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def attach_instances(
        self,
        body: ActionAttachInstancesRequest | ActionAttachInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches one or more EC2 instances to the specified Auto Scaling group. When you attach instances, Amazon EC2
        Auto Scaling increases the desired capacity of the group by the number of instances being attached. If the
        number of instances being attached plus the desired capacity of the group exceeds the maximum size of the group,
        the operation fails. If there is a Classic Load Balancer attached to your Auto Scaling group, the instances are
        also registered with the load balancer. If there are target groups attached to your Auto Scaling group, the
        instances are also registered with the target groups. For more information, see Detach or attach instances in
        the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attach_instances(body, request_options=request_options))

    def batch_put_scheduled_update_group_action(
        self,
        body: ActionBatchPutScheduledUpdateGroupActionRequest | ActionBatchPutScheduledUpdateGroupActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates one or more scheduled scaling actions for an Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsFault; LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_put_scheduled_update_group_action(body, request_options=request_options)
        )

    def cancel_instance_refresh(
        self,
        body: ActionCancelInstanceRefreshRequest | ActionCancelInstanceRefreshRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an instance refresh or rollback that is in progress. If an instance refresh or rollback is not in
        progress, an ActiveInstanceRefreshNotFound error occurs. This operation is part of the instance refresh feature
        in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group after you make
        configuration changes. When you cancel an instance refresh, this does not roll back any changes that it made.
        Use the RollbackInstanceRefresh API to roll back instead.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActiveInstanceRefreshNotFoundFault; LimitExceededFault ResourceContentionFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.cancel_instance_refresh(body, request_options=request_options))

    def complete_lifecycle_action(
        self,
        body: ActionCompleteLifecycleActionRequest | ActionCompleteLifecycleActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Completes the lifecycle action for the specified token or instance with the specified result. This step is a
        part of the procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template
        or launch configuration with a user data script that runs while an instance is in a wait state due to a
        lifecycle hook. (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your
        Lambda function when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a
        notification target and an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The
        role allows Amazon EC2 Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook.
        Specify whether the hook is used when the instances launch or terminate. If you need more time, record the
        lifecycle action heartbeat to keep the instance in a wait state. If you finish before the timeout period ends,
        send a callback by using the CompleteLifecycleAction API call. For more information, see Complete a lifecycle
        action in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.complete_lifecycle_action(body, request_options=request_options))

    def create_or_update_tags(
        self,
        body: ActionCreateOrUpdateTagsRequest | ActionCreateOrUpdateTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates tags for the specified Auto Scaling group. When you specify a tag with a key that already
        exists, the operation overwrites the previous tag definition, and you do not get an error message. For more
        information, see Tag Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsFault; LimitExceededFault; ResourceInUseFault ResourceContentionFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_or_update_tags(body, request_options=request_options))

    def delete_tags(
        self,
        body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified tags.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ResourceInUseFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_tags(body, request_options=request_options))

    def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the current Amazon EC2 Auto Scaling resource quotas for your account. When you establish an Amazon
        Web Services account, the account has initial quotas on the maximum number of Auto Scaling groups and launch
        configurations that you can create in a given Region. For more information, see Quotas for Amazon EC2 Auto
        Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_account_limits(body, request_options=request_options))

    def describe_account_settings(
        self,
        body: ActionDescribeAccountSettingsRequest | ActionDescribeAccountSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the current Amazon EC2 Auto Scaling account settings for your account. Account settings are a
        framework that allows you to enable or disable features for your account. The framework also gives you
        visibility into features that will be enforced by a given date, providing a time window to prepare for
        backwards-incompatible changes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_account_settings(body, request_options=request_options))

    def describe_adjustment_types(
        self,
        body: ActionDescribeAdjustmentTypesRequest | ActionDescribeAdjustmentTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the available adjustment types for step scaling and simple scaling policies. The following
        adjustment types are supported: ChangeInCapacity ExactCapacity PercentChangeInCapacity

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_adjustment_types(body, request_options=request_options))

    def describe_auto_scaling_instances(
        self,
        body: ActionDescribeAutoScalingInstancesRequest | ActionDescribeAutoScalingInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the Auto Scaling instances in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_auto_scaling_instances(body, request_options=request_options))

    def describe_auto_scaling_notification_types(
        self,
        body: ActionDescribeAutoScalingNotificationTypesRequest | ActionDescribeAutoScalingNotificationTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the notification types that are supported by Amazon EC2 Auto Scaling.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_auto_scaling_notification_types(body, request_options=request_options)
        )

    def describe_instance_refreshes(
        self,
        body: ActionDescribeInstanceRefreshesRequest | ActionDescribeInstanceRefreshesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the instance refreshes for the specified Auto Scaling group from the previous six
        weeks. This operation is part of the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update
        instances in your Auto Scaling group after you make configuration changes. To help you determine the status of
        an instance refresh, Amazon EC2 Auto Scaling returns information about the instance refreshes you previously
        initiated, including their status, start time, end time, the percentage of the instance refresh that is
        complete, and the number of instances remaining to update before the instance refresh is complete. If a rollback
        is initiated while an instance refresh is in progress, Amazon EC2 Auto Scaling also returns information about
        the rollback of the instance refresh.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_instance_refreshes(body, request_options=request_options))

    def describe_lifecycle_hook_types(
        self,
        body: ActionDescribeLifecycleHookTypesRequest | ActionDescribeLifecycleHookTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the available types of lifecycle hooks. The following hook types are supported:
        autoscaling:EC2_INSTANCE_LAUNCHING autoscaling:EC2_INSTANCE_TERMINATING

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_lifecycle_hook_types(body, request_options=request_options))

    def describe_metric_collection_types(
        self,
        body: ActionDescribeMetricCollectionTypesRequest | ActionDescribeMetricCollectionTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the available CloudWatch metrics for Amazon EC2 Auto Scaling.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_metric_collection_types(body, request_options=request_options))

    def describe_scaling_activities(
        self,
        body: ActionDescribeScalingActivitiesRequest | ActionDescribeScalingActivitiesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the scaling activities in the account and Region. When scaling events occur, you see a
        record of the scaling activity in the scaling activities. For more information, see Verify a scaling activity
        for an Auto Scaling group in the Amazon EC2 Auto Scaling User Guide. If the scaling event succeeds, the value of
        the StatusCode element in the response is Successful. If an attempt to launch instances failed, the StatusCode
        value is Failed or Cancelled and the StatusMessage element in the response indicates the cause of the failure.
        For help interpreting the StatusMessage, see Troubleshooting Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_scaling_activities(body, request_options=request_options))

    def describe_scaling_plan_resources(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the scalable resources in the specified scaling plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentUpdateException; InternalServiceException InvalidNextTokenException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_scaling_plan_resources(x_amz_target, request_options=request_options)
        )

    def describe_scaling_process_types(
        self,
        body: ActionDescribeScalingProcessTypesRequest | ActionDescribeScalingProcessTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the scaling process types for use with the ResumeProcesses and SuspendProcesses APIs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_scaling_process_types(body, request_options=request_options))

    def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified tags. You can use filters to limit the results. For example, you can query for the
        tags for a specific Auto Scaling group. You can specify multiple values for a filter. A tag must match at least
        one of the specified values for it to be included in the results. You can also specify multiple filters. The
        result includes information for a particular tag only if it matches all the filters. If there's no match, no
        special message is returned. For more information, see Tag Auto Scaling groups and instances in the Amazon EC2
        Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_tags(body, request_options=request_options))

    def describe_termination_policy_types(
        self,
        body: ActionDescribeTerminationPolicyTypesRequest | ActionDescribeTerminationPolicyTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the termination policies supported by Amazon EC2 Auto Scaling. For more information, see Configure
        termination policies for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_termination_policy_types(body, request_options=request_options))

    def detach_instances(
        self,
        body: ActionDetachInstancesRequest | ActionDetachInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes one or more instances from the specified Auto Scaling group. After the instances are detached, you
        can manage them independent of the Auto Scaling group. If you do not specify the option to decrement the desired
        capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are detached. If there is a
        Classic Load Balancer attached to the Auto Scaling group, the instances are deregistered from the load balancer.
        If there are target groups attached to the Auto Scaling group, the instances are deregistered from the target
        groups. For more information, see Detach or attach instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_instances(body, request_options=request_options))

    def disable_metrics_collection(
        self,
        body: ActionDisableMetricsCollectionRequest | ActionDisableMetricsCollectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables group metrics collection for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_metrics_collection(body, request_options=request_options))

    def enable_metrics_collection(
        self,
        body: ActionEnableMetricsCollectionRequest | ActionEnableMetricsCollectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables group metrics collection for the specified Auto Scaling group. You can use these metrics to track
        changes in an Auto Scaling group and to set alarms on threshold values. You can view group metrics using the
        Amazon EC2 Auto Scaling console or the CloudWatch console. For more information, see Monitor CloudWatch metrics
        for your Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_metrics_collection(body, request_options=request_options))

    def enter_standby(
        self,
        body: ActionEnterStandbyRequest | ActionEnterStandbyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Moves the specified instances into the standby state. If you choose to decrement the desired capacity of the
        Auto Scaling group, the instances can enter standby as long as the desired capacity of the Auto Scaling group
        after the instances are placed into standby is equal to or greater than the minimum capacity of the group. If
        you choose not to decrement the desired capacity of the Auto Scaling group, the Auto Scaling group launches new
        instances to replace the instances on standby. For more information, see Temporarily removing instances from
        your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enter_standby(body, request_options=request_options))

    def exit_standby(
        self,
        body: ActionExitStandbyRequest | ActionExitStandbyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Moves the specified instances out of the standby state. After you put the instances back in service, the
        desired capacity is incremented. For more information, see Temporarily removing instances from your Auto Scaling
        group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.exit_standby(body, request_options=request_options))

    def get_predictive_scaling_forecast(
        self,
        body: ActionGetPredictiveScalingForecastRequest | ActionGetPredictiveScalingForecastRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the forecast data for a predictive scaling policy. Load forecasts are predictions of the hourly
        load values using historical load data from CloudWatch and an analysis of historical trends. Capacity forecasts
        are represented as predicted values for the minimum capacity that is needed on an hourly basis, based on the
        hourly load forecast. A minimum of 24 hours of data is required to create the initial forecasts. However, having
        a full 14 days of historical data results in more accurate forecasts. For more information, see Predictive
        scaling for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_predictive_scaling_forecast(body, request_options=request_options))

    def get_scaling_plan_resource_forecast_data(
        self,
        x_amz_target: XAmzTargetGetScalingPlanResourceForecastDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the forecast data for a scalable resource. Capacity forecasts are represented as predicted values,
        or data points, that are calculated using historical data points from a specified CloudWatch load metric. Data
        points are available for up to 56 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_scaling_plan_resource_forecast_data(
                x_amz_target, request_options=request_options
            ),
        )

    def launch_instances(
        self,
        body: ActionLaunchInstancesRequest | ActionLaunchInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Launches a specified number of instances in an Auto Scaling group. Returns instance IDs and other details if
        launch is successful or error details if launch is unsuccessful.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IdempotentCallInProgressFault; ResourceContentionFault IdempotentParameterMismatchError ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.launch_instances(body, request_options=request_options))

    def put_account_setting(
        self,
        body: ActionPutAccountSettingRequest | ActionPutAccountSettingRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an account setting for your account. You can use this operation to opt in or opt out of features
        provided through account settings when permitted. Account settings give you control over features that might
        have backwards-incompatible changes. When Amazon EC2 Auto Scaling introduces such changes, account settings
        allow you to test and adopt new features. Some account settings are enforced after a specified date. This means
        that after the enforcement date, you can no longer modify the setting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_account_setting(body, request_options=request_options))

    def put_scaling_policy(
        self,
        body: ActionPutScalingPolicyRequest | ActionPutScalingPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a scaling policy for an Auto Scaling group. Scaling policies are used to scale an Auto
        Scaling group based on configurable metrics. If no policies are defined, the dynamic scaling and predictive
        scaling features are not used. For more information about using dynamic scaling, see Target tracking scaling
        policies and Step and simple scaling policies in the Amazon EC2 Auto Scaling User Guide. For more information
        about using predictive scaling, see Predictive scaling for Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide. You can view the scaling policies for an Auto Scaling group using the DescribePolicies API
        call. If you are no longer using a scaling policy, you can delete it by calling the DeletePolicy API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_scaling_policy(body, request_options=request_options))

    def put_scheduled_update_group_action(
        self,
        body: ActionPutScheduledUpdateGroupActionRequest | ActionPutScheduledUpdateGroupActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a scheduled scaling action for an Auto Scaling group. For more information, see Scheduled
        scaling in the Amazon EC2 Auto Scaling User Guide. You can view the scheduled actions for an Auto Scaling group
        using the DescribeScheduledActions API call. If you are no longer using a scheduled action, you can delete it by
        calling the DeleteScheduledAction API. If you try to schedule your action in the past, Amazon EC2 Auto Scaling
        returns an error message.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsFault; LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_scheduled_update_group_action(body, request_options=request_options))

    def record_lifecycle_action_heartbeat(
        self,
        body: ActionRecordLifecycleActionHeartbeatRequest | ActionRecordLifecycleActionHeartbeatRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Records a heartbeat for the lifecycle action associated with the specified token or instance. This extends
        the timeout by the length of time defined using the PutLifecycleHook API call. This step is a part of the
        procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch
        configuration with a user data script that runs while an instance is in a wait state due to a lifecycle hook.
        (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your Lambda function
        when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a notification target and
        an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2
        Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook. Specify whether the
        hook is used when the instances launch or terminate. If you need more time, record the lifecycle action
        heartbeat to keep the instance in a wait state. If you finish before the timeout period ends, send a callback by
        using the CompleteLifecycleAction API call. For more information, see Amazon EC2 Auto Scaling lifecycle hooks i

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.record_lifecycle_action_heartbeat(body, request_options=request_options))

    def resume_processes(
        self,
        body: ActionResumeProcessesRequest | ActionResumeProcessesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Resumes the specified suspended auto scaling processes, or all suspended process, for the specified Auto
        Scaling group. For more information, see Suspend and resume Amazon EC2 Auto Scaling processes in the Amazon EC2
        Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ResourceInUseFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.resume_processes(body, request_options=request_options))

    def rollback_instance_refresh(
        self,
        body: ActionRollbackInstanceRefreshRequest | ActionRollbackInstanceRefreshRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an instance refresh that is in progress and rolls back any changes that it made. Amazon EC2 Auto
        Scaling replaces any instances that were replaced during the instance refresh. This restores your Auto Scaling
        group to the configuration that it was using before the start of the instance refresh. This operation is part of
        the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling
        group after you make configuration changes. A rollback is not supported in the following situations: There is no
        desired configuration specified for the instance refresh. The Auto Scaling group has a launch template that uses
        an Amazon Web Services Systems Manager parameter instead of an AMI ID for the ImageId property. The Auto Scaling
        group uses the launch template's $Latest or $Default version. When you receive a successful response from this
        operation, Amazon EC2 Auto Scaling immediately begins replacing instances. You can check the status of this
        operation through the DescribeInstanceRefreshes API operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActiveInstanceRefreshNotFoundFault; IrreversibleInstanceRefreshFault; LimitExceededFault
                ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.rollback_instance_refresh(body, request_options=request_options))

    def set_desired_capacity(
        self,
        body: ActionSetDesiredCapacityRequest | ActionSetDesiredCapacityRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the size of the specified Auto Scaling group. If a scale-in activity occurs as a result of a new
        DesiredCapacity value that is lower than the current size of the group, the Auto Scaling group uses its
        termination policy to determine which instances to terminate. For more information, see Manual scaling in the
        Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ScalingActivityInProgressFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_desired_capacity(body, request_options=request_options))

    def set_instance_health(
        self,
        body: ActionSetInstanceHealthRequest | ActionSetInstanceHealthRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the health status of the specified instance. For more information, see Set up a custom health check for
        your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_instance_health(body, request_options=request_options))

    def set_instance_protection(
        self,
        body: ActionSetInstanceProtectionRequest | ActionSetInstanceProtectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the instance protection settings of the specified instances. This operation cannot be called on
        instances in a warm pool. For more information, see Use instance scale-in protection in the Amazon EC2 Auto
        Scaling User Guide. If you exceed your maximum limit of instance IDs, which is 50 per Auto Scaling group, the
        call fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_instance_protection(body, request_options=request_options))

    def start_instance_refresh(
        self,
        body: ActionStartInstanceRefreshRequest | ActionStartInstanceRefreshRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts an instance refresh. This operation is part of the instance refresh feature in Amazon EC2 Auto
        Scaling, which helps you update instances in your Auto Scaling group. This feature is helpful, for example, when
        you have a new AMI or a new user data script. You just need to create a new launch template that specifies the
        new AMI or user data script. Then start an instance refresh to immediately begin the process of updating
        instances in the group. If successful, the request's response contains a unique ID that you can use to track the
        progress of the instance refresh. To query its status, call the DescribeInstanceRefreshes API. To describe the
        instance refreshes that have already run, call the DescribeInstanceRefreshes API. To cancel an instance refresh
        that is in progress, use the CancelInstanceRefresh API. An instance refresh might fail for several reasons, such
        as EC2 launch failures, misconfigured health checks, or not ignoring or allowing the termination of instances
        that are in Standby state or protected from scale in. You can monitor for failed EC2 launches using the scaling
        activities. To find the scaling activities, call the DescribeScalingActivities API. If you enable

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceRefreshInProgressFault; LimitExceededFault ResourceContentionFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.start_instance_refresh(body, request_options=request_options))

    def suspend_processes(
        self,
        body: ActionSuspendProcessesRequest | ActionSuspendProcessesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Suspends the specified auto scaling processes, or all processes, for the specified Auto Scaling group. If you
        suspend either the Launch or Terminate process types, it can prevent other process types from functioning
        properly. For more information, see Suspend and resume Amazon EC2 Auto Scaling processes in the Amazon EC2 Auto
        Scaling User Guide. To resume processes that have been suspended, call the ResumeProcesses API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ResourceInUseFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.suspend_processes(body, request_options=request_options))

    def terminate_instance_in_auto_scaling_group(
        self,
        body: ActionTerminateInstanceInAutoScalingGroupRequest | ActionTerminateInstanceInAutoScalingGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Terminates the specified instance and optionally adjusts the desired group size. This operation cannot be
        called on instances in a warm pool. This call simply makes a termination request. The instances are not
        terminated immediately. When an instance is terminated, the instance status changes to terminated. You can't
        connect to or start an instance after you've terminated it. If you do not specify the option to decrement the
        desired capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are terminated. To
        terminate multiple instances in a single call, use the InstanceIds and AutoScalingGroupName parameters instead
        of InstanceId. When terminating multiple instances, the response populates Activities instead of Activity. By
        default, Amazon EC2 Auto Scaling balances instances across all Availability Zones. If you decrement the desired
        capacity, your Auto Scaling group can become unbalanced between Availability Zones. Amazon EC2 Auto Scaling
        tries to rebalance the group, and rebalancing might terminate instances in other zones. For more information,
        see Manual scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ScalingActivityInProgressFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.terminate_instance_in_auto_scaling_group(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def attach_instances(
        self,
        body: ActionAttachInstancesRequest | ActionAttachInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches one or more EC2 instances to the specified Auto Scaling group. When you attach instances, Amazon EC2
        Auto Scaling increases the desired capacity of the group by the number of instances being attached. If the
        number of instances being attached plus the desired capacity of the group exceeds the maximum size of the group,
        the operation fails. If there is a Classic Load Balancer attached to your Auto Scaling group, the instances are
        also registered with the load balancer. If there are target groups attached to your Auto Scaling group, the
        instances are also registered with the target groups. For more information, see Detach or attach instances in
        the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.attach_instances(body, request_options=request_options))

    async def batch_put_scheduled_update_group_action(
        self,
        body: ActionBatchPutScheduledUpdateGroupActionRequest | ActionBatchPutScheduledUpdateGroupActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates one or more scheduled scaling actions for an Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsFault; LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_put_scheduled_update_group_action(body, request_options=request_options)
        )

    async def cancel_instance_refresh(
        self,
        body: ActionCancelInstanceRefreshRequest | ActionCancelInstanceRefreshRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an instance refresh or rollback that is in progress. If an instance refresh or rollback is not in
        progress, an ActiveInstanceRefreshNotFound error occurs. This operation is part of the instance refresh feature
        in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group after you make
        configuration changes. When you cancel an instance refresh, this does not roll back any changes that it made.
        Use the RollbackInstanceRefresh API to roll back instead.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActiveInstanceRefreshNotFoundFault; LimitExceededFault ResourceContentionFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_instance_refresh(body, request_options=request_options))

    async def complete_lifecycle_action(
        self,
        body: ActionCompleteLifecycleActionRequest | ActionCompleteLifecycleActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Completes the lifecycle action for the specified token or instance with the specified result. This step is a
        part of the procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template
        or launch configuration with a user data script that runs while an instance is in a wait state due to a
        lifecycle hook. (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your
        Lambda function when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a
        notification target and an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The
        role allows Amazon EC2 Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook.
        Specify whether the hook is used when the instances launch or terminate. If you need more time, record the
        lifecycle action heartbeat to keep the instance in a wait state. If you finish before the timeout period ends,
        send a callback by using the CompleteLifecycleAction API call. For more information, see Complete a lifecycle
        action in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.complete_lifecycle_action(body, request_options=request_options))

    async def create_or_update_tags(
        self,
        body: ActionCreateOrUpdateTagsRequest | ActionCreateOrUpdateTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates tags for the specified Auto Scaling group. When you specify a tag with a key that already
        exists, the operation overwrites the previous tag definition, and you do not get an error message. For more
        information, see Tag Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsFault; LimitExceededFault; ResourceInUseFault ResourceContentionFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_or_update_tags(body, request_options=request_options))

    async def delete_tags(
        self,
        body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified tags.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ResourceInUseFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_tags(body, request_options=request_options))

    async def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the current Amazon EC2 Auto Scaling resource quotas for your account. When you establish an Amazon
        Web Services account, the account has initial quotas on the maximum number of Auto Scaling groups and launch
        configurations that you can create in a given Region. For more information, see Quotas for Amazon EC2 Auto
        Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_account_limits(body, request_options=request_options))

    async def describe_account_settings(
        self,
        body: ActionDescribeAccountSettingsRequest | ActionDescribeAccountSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the current Amazon EC2 Auto Scaling account settings for your account. Account settings are a
        framework that allows you to enable or disable features for your account. The framework also gives you
        visibility into features that will be enforced by a given date, providing a time window to prepare for
        backwards-incompatible changes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_account_settings(body, request_options=request_options))

    async def describe_adjustment_types(
        self,
        body: ActionDescribeAdjustmentTypesRequest | ActionDescribeAdjustmentTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the available adjustment types for step scaling and simple scaling policies. The following
        adjustment types are supported: ChangeInCapacity ExactCapacity PercentChangeInCapacity

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_adjustment_types(body, request_options=request_options))

    async def describe_auto_scaling_instances(
        self,
        body: ActionDescribeAutoScalingInstancesRequest | ActionDescribeAutoScalingInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the Auto Scaling instances in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_auto_scaling_instances(body, request_options=request_options)
        )

    async def describe_auto_scaling_notification_types(
        self,
        body: ActionDescribeAutoScalingNotificationTypesRequest | ActionDescribeAutoScalingNotificationTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the notification types that are supported by Amazon EC2 Auto Scaling.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_auto_scaling_notification_types(
                body, request_options=request_options
            ),
        )

    async def describe_instance_refreshes(
        self,
        body: ActionDescribeInstanceRefreshesRequest | ActionDescribeInstanceRefreshesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the instance refreshes for the specified Auto Scaling group from the previous six
        weeks. This operation is part of the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update
        instances in your Auto Scaling group after you make configuration changes. To help you determine the status of
        an instance refresh, Amazon EC2 Auto Scaling returns information about the instance refreshes you previously
        initiated, including their status, start time, end time, the percentage of the instance refresh that is
        complete, and the number of instances remaining to update before the instance refresh is complete. If a rollback
        is initiated while an instance refresh is in progress, Amazon EC2 Auto Scaling also returns information about
        the rollback of the instance refresh.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_instance_refreshes(body, request_options=request_options))

    async def describe_lifecycle_hook_types(
        self,
        body: ActionDescribeLifecycleHookTypesRequest | ActionDescribeLifecycleHookTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the available types of lifecycle hooks. The following hook types are supported:
        autoscaling:EC2_INSTANCE_LAUNCHING autoscaling:EC2_INSTANCE_TERMINATING

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_lifecycle_hook_types(body, request_options=request_options)
        )

    async def describe_metric_collection_types(
        self,
        body: ActionDescribeMetricCollectionTypesRequest | ActionDescribeMetricCollectionTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the available CloudWatch metrics for Amazon EC2 Auto Scaling.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_metric_collection_types(body, request_options=request_options)
        )

    async def describe_scaling_activities(
        self,
        body: ActionDescribeScalingActivitiesRequest | ActionDescribeScalingActivitiesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the scaling activities in the account and Region. When scaling events occur, you see a
        record of the scaling activity in the scaling activities. For more information, see Verify a scaling activity
        for an Auto Scaling group in the Amazon EC2 Auto Scaling User Guide. If the scaling event succeeds, the value of
        the StatusCode element in the response is Successful. If an attempt to launch instances failed, the StatusCode
        value is Failed or Cancelled and the StatusMessage element in the response indicates the cause of the failure.
        For help interpreting the StatusMessage, see Troubleshooting Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_scaling_activities(body, request_options=request_options))

    async def describe_scaling_plan_resources(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes the scalable resources in the specified scaling plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentUpdateException; InternalServiceException InvalidNextTokenException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_scaling_plan_resources(x_amz_target, request_options=request_options)
        )

    async def describe_scaling_process_types(
        self,
        body: ActionDescribeScalingProcessTypesRequest | ActionDescribeScalingProcessTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the scaling process types for use with the ResumeProcesses and SuspendProcesses APIs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_scaling_process_types(body, request_options=request_options)
        )

    async def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified tags. You can use filters to limit the results. For example, you can query for the
        tags for a specific Auto Scaling group. You can specify multiple values for a filter. A tag must match at least
        one of the specified values for it to be included in the results. You can also specify multiple filters. The
        result includes information for a particular tag only if it matches all the filters. If there's no match, no
        special message is returned. For more information, see Tag Auto Scaling groups and instances in the Amazon EC2
        Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_tags(body, request_options=request_options))

    async def describe_termination_policy_types(
        self,
        body: ActionDescribeTerminationPolicyTypesRequest | ActionDescribeTerminationPolicyTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the termination policies supported by Amazon EC2 Auto Scaling. For more information, see Configure
        termination policies for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_termination_policy_types(body, request_options=request_options)
        )

    async def detach_instances(
        self,
        body: ActionDetachInstancesRequest | ActionDetachInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes one or more instances from the specified Auto Scaling group. After the instances are detached, you
        can manage them independent of the Auto Scaling group. If you do not specify the option to decrement the desired
        capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are detached. If there is a
        Classic Load Balancer attached to the Auto Scaling group, the instances are deregistered from the load balancer.
        If there are target groups attached to the Auto Scaling group, the instances are deregistered from the target
        groups. For more information, see Detach or attach instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_instances(body, request_options=request_options))

    async def disable_metrics_collection(
        self,
        body: ActionDisableMetricsCollectionRequest | ActionDisableMetricsCollectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables group metrics collection for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_metrics_collection(body, request_options=request_options))

    async def enable_metrics_collection(
        self,
        body: ActionEnableMetricsCollectionRequest | ActionEnableMetricsCollectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables group metrics collection for the specified Auto Scaling group. You can use these metrics to track
        changes in an Auto Scaling group and to set alarms on threshold values. You can view group metrics using the
        Amazon EC2 Auto Scaling console or the CloudWatch console. For more information, see Monitor CloudWatch metrics
        for your Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_metrics_collection(body, request_options=request_options))

    async def enter_standby(
        self,
        body: ActionEnterStandbyRequest | ActionEnterStandbyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Moves the specified instances into the standby state. If you choose to decrement the desired capacity of the
        Auto Scaling group, the instances can enter standby as long as the desired capacity of the Auto Scaling group
        after the instances are placed into standby is equal to or greater than the minimum capacity of the group. If
        you choose not to decrement the desired capacity of the Auto Scaling group, the Auto Scaling group launches new
        instances to replace the instances on standby. For more information, see Temporarily removing instances from
        your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enter_standby(body, request_options=request_options))

    async def exit_standby(
        self,
        body: ActionExitStandbyRequest | ActionExitStandbyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Moves the specified instances out of the standby state. After you put the instances back in service, the
        desired capacity is incremented. For more information, see Temporarily removing instances from your Auto Scaling
        group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.exit_standby(body, request_options=request_options))

    async def get_predictive_scaling_forecast(
        self,
        body: ActionGetPredictiveScalingForecastRequest | ActionGetPredictiveScalingForecastRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the forecast data for a predictive scaling policy. Load forecasts are predictions of the hourly
        load values using historical load data from CloudWatch and an analysis of historical trends. Capacity forecasts
        are represented as predicted values for the minimum capacity that is needed on an hourly basis, based on the
        hourly load forecast. A minimum of 24 hours of data is required to create the initial forecasts. However, having
        a full 14 days of historical data results in more accurate forecasts. For more information, see Predictive
        scaling for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_predictive_scaling_forecast(body, request_options=request_options)
        )

    async def get_scaling_plan_resource_forecast_data(
        self,
        x_amz_target: XAmzTargetGetScalingPlanResourceForecastDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the forecast data for a scalable resource. Capacity forecasts are represented as predicted values,
        or data points, that are calculated using historical data points from a specified CloudWatch load metric. Data
        points are available for up to 56 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_scaling_plan_resource_forecast_data(
                x_amz_target, request_options=request_options
            ),
        )

    async def launch_instances(
        self,
        body: ActionLaunchInstancesRequest | ActionLaunchInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Launches a specified number of instances in an Auto Scaling group. Returns instance IDs and other details if
        launch is successful or error details if launch is unsuccessful.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IdempotentCallInProgressFault; ResourceContentionFault IdempotentParameterMismatchError ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.launch_instances(body, request_options=request_options))

    async def put_account_setting(
        self,
        body: ActionPutAccountSettingRequest | ActionPutAccountSettingRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an account setting for your account. You can use this operation to opt in or opt out of features
        provided through account settings when permitted. Account settings give you control over features that might
        have backwards-incompatible changes. When Amazon EC2 Auto Scaling introduces such changes, account settings
        allow you to test and adopt new features. Some account settings are enforced after a specified date. This means
        that after the enforcement date, you can no longer modify the setting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_account_setting(body, request_options=request_options))

    async def put_scaling_policy(
        self,
        body: ActionPutScalingPolicyRequest | ActionPutScalingPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a scaling policy for an Auto Scaling group. Scaling policies are used to scale an Auto
        Scaling group based on configurable metrics. If no policies are defined, the dynamic scaling and predictive
        scaling features are not used. For more information about using dynamic scaling, see Target tracking scaling
        policies and Step and simple scaling policies in the Amazon EC2 Auto Scaling User Guide. For more information
        about using predictive scaling, see Predictive scaling for Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide. You can view the scaling policies for an Auto Scaling group using the DescribePolicies API
        call. If you are no longer using a scaling policy, you can delete it by calling the DeletePolicy API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_scaling_policy(body, request_options=request_options))

    async def put_scheduled_update_group_action(
        self,
        body: ActionPutScheduledUpdateGroupActionRequest | ActionPutScheduledUpdateGroupActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a scheduled scaling action for an Auto Scaling group. For more information, see Scheduled
        scaling in the Amazon EC2 Auto Scaling User Guide. You can view the scheduled actions for an Auto Scaling group
        using the DescribeScheduledActions API call. If you are no longer using a scheduled action, you can delete it by
        calling the DeleteScheduledAction API. If you try to schedule your action in the past, Amazon EC2 Auto Scaling
        returns an error message.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsFault; LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_scheduled_update_group_action(body, request_options=request_options)
        )

    async def record_lifecycle_action_heartbeat(
        self,
        body: ActionRecordLifecycleActionHeartbeatRequest | ActionRecordLifecycleActionHeartbeatRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Records a heartbeat for the lifecycle action associated with the specified token or instance. This extends
        the timeout by the length of time defined using the PutLifecycleHook API call. This step is a part of the
        procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch
        configuration with a user data script that runs while an instance is in a wait state due to a lifecycle hook.
        (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your Lambda function
        when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a notification target and
        an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2
        Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook. Specify whether the
        hook is used when the instances launch or terminate. If you need more time, record the lifecycle action
        heartbeat to keep the instance in a wait state. If you finish before the timeout period ends, send a callback by
        using the CompleteLifecycleAction API call. For more information, see Amazon EC2 Auto Scaling lifecycle hooks i

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.record_lifecycle_action_heartbeat(body, request_options=request_options)
        )

    async def resume_processes(
        self,
        body: ActionResumeProcessesRequest | ActionResumeProcessesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Resumes the specified suspended auto scaling processes, or all suspended process, for the specified Auto
        Scaling group. For more information, see Suspend and resume Amazon EC2 Auto Scaling processes in the Amazon EC2
        Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ResourceInUseFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.resume_processes(body, request_options=request_options))

    async def rollback_instance_refresh(
        self,
        body: ActionRollbackInstanceRefreshRequest | ActionRollbackInstanceRefreshRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels an instance refresh that is in progress and rolls back any changes that it made. Amazon EC2 Auto
        Scaling replaces any instances that were replaced during the instance refresh. This restores your Auto Scaling
        group to the configuration that it was using before the start of the instance refresh. This operation is part of
        the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling
        group after you make configuration changes. A rollback is not supported in the following situations: There is no
        desired configuration specified for the instance refresh. The Auto Scaling group has a launch template that uses
        an Amazon Web Services Systems Manager parameter instead of an AMI ID for the ImageId property. The Auto Scaling
        group uses the launch template's $Latest or $Default version. When you receive a successful response from this
        operation, Amazon EC2 Auto Scaling immediately begins replacing instances. You can check the status of this
        operation through the DescribeInstanceRefreshes API operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActiveInstanceRefreshNotFoundFault; IrreversibleInstanceRefreshFault; LimitExceededFault
                ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.rollback_instance_refresh(body, request_options=request_options))

    async def set_desired_capacity(
        self,
        body: ActionSetDesiredCapacityRequest | ActionSetDesiredCapacityRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the size of the specified Auto Scaling group. If a scale-in activity occurs as a result of a new
        DesiredCapacity value that is lower than the current size of the group, the Auto Scaling group uses its
        termination policy to determine which instances to terminate. For more information, see Manual scaling in the
        Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ScalingActivityInProgressFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_desired_capacity(body, request_options=request_options))

    async def set_instance_health(
        self,
        body: ActionSetInstanceHealthRequest | ActionSetInstanceHealthRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the health status of the specified instance. For more information, see Set up a custom health check for
        your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_instance_health(body, request_options=request_options))

    async def set_instance_protection(
        self,
        body: ActionSetInstanceProtectionRequest | ActionSetInstanceProtectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the instance protection settings of the specified instances. This operation cannot be called on
        instances in a warm pool. For more information, see Use instance scale-in protection in the Amazon EC2 Auto
        Scaling User Guide. If you exceed your maximum limit of instance IDs, which is 50 per Auto Scaling group, the
        call fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_instance_protection(body, request_options=request_options))

    async def start_instance_refresh(
        self,
        body: ActionStartInstanceRefreshRequest | ActionStartInstanceRefreshRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts an instance refresh. This operation is part of the instance refresh feature in Amazon EC2 Auto
        Scaling, which helps you update instances in your Auto Scaling group. This feature is helpful, for example, when
        you have a new AMI or a new user data script. You just need to create a new launch template that specifies the
        new AMI or user data script. Then start an instance refresh to immediately begin the process of updating
        instances in the group. If successful, the request's response contains a unique ID that you can use to track the
        progress of the instance refresh. To query its status, call the DescribeInstanceRefreshes API. To describe the
        instance refreshes that have already run, call the DescribeInstanceRefreshes API. To cancel an instance refresh
        that is in progress, use the CancelInstanceRefresh API. An instance refresh might fail for several reasons, such
        as EC2 launch failures, misconfigured health checks, or not ignoring or allowing the termination of instances
        that are in Standby state or protected from scale in. You can monitor for failed EC2 launches using the scaling
        activities. To find the scaling activities, call the DescribeScalingActivities API. If you enable

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceRefreshInProgressFault; LimitExceededFault ResourceContentionFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.start_instance_refresh(body, request_options=request_options))

    async def suspend_processes(
        self,
        body: ActionSuspendProcessesRequest | ActionSuspendProcessesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Suspends the specified auto scaling processes, or all processes, for the specified Auto Scaling group. If you
        suspend either the Launch or Terminate process types, it can prevent other process types from functioning
        properly. For more information, see Suspend and resume Amazon EC2 Auto Scaling processes in the Amazon EC2 Auto
        Scaling User Guide. To resume processes that have been suspended, call the ResumeProcesses API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ResourceInUseFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.suspend_processes(body, request_options=request_options))

    async def terminate_instance_in_auto_scaling_group(
        self,
        body: ActionTerminateInstanceInAutoScalingGroupRequest | ActionTerminateInstanceInAutoScalingGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Terminates the specified instance and optionally adjusts the desired group size. This operation cannot be
        called on instances in a warm pool. This call simply makes a termination request. The instances are not
        terminated immediately. When an instance is terminated, the instance status changes to terminated. You can't
        connect to or start an instance after you've terminated it. If you do not specify the option to decrement the
        desired capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are terminated. To
        terminate multiple instances in a single call, use the InstanceIds and AutoScalingGroupName parameters instead
        of InstanceId. When terminating multiple instances, the response populates Activities instead of Activity. By
        default, Amazon EC2 Auto Scaling balances instances across all Availability Zones. If you decrement the desired
        capacity, your Auto Scaling group can become unbalanced between Availability Zones. Amazon EC2 Auto Scaling
        tries to rebalance the group, and rebalancing might terminate instances in other zones. For more information,
        see Manual scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ScalingActivityInProgressFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.terminate_instance_in_auto_scaling_group(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_instances(
        self,
        body: ActionAttachInstancesRequest | ActionAttachInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachInstancesErrorBody]:
        """Attaches one or more EC2 instances to the specified Auto Scaling group. When you attach instances, Amazon EC2
        Auto Scaling increases the desired capacity of the group by the number of instances being attached. If the
        number of instances being attached plus the desired capacity of the group exceeds the maximum size of the group,
        the operation fails. If there is a Classic Load Balancer attached to your Auto Scaling group, the instances are
        also registered with the load balancer. If there are target groups attached to your Auto Scaling group, the
        instances are also registered with the target groups. For more information, see Detach or attach instances in
        the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachInstancesRequest | ActionAttachInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_instances_error_mapper,
            request_options=request_options,
        )

    def batch_put_scheduled_update_group_action(
        self,
        body: ActionBatchPutScheduledUpdateGroupActionRequest | ActionBatchPutScheduledUpdateGroupActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchPutScheduledUpdateGroupActionErrorBody]:
        """Creates or updates one or more scheduled scaling actions for an Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchPutScheduledUpdateGroupAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionBatchPutScheduledUpdateGroupActionRequest
                        | ActionBatchPutScheduledUpdateGroupActionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_put_scheduled_update_group_action_error_mapper,
            request_options=request_options,
        )

    def cancel_instance_refresh(
        self,
        body: ActionCancelInstanceRefreshRequest | ActionCancelInstanceRefreshRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelInstanceRefreshErrorBody]:
        """Cancels an instance refresh or rollback that is in progress. If an instance refresh or rollback is not in
        progress, an ActiveInstanceRefreshNotFound error occurs. This operation is part of the instance refresh feature
        in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group after you make
        configuration changes. When you cancel an instance refresh, this does not roll back any changes that it made.
        Use the RollbackInstanceRefresh API to roll back instead.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelInstanceRefresh"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelInstanceRefreshRequest | ActionCancelInstanceRefreshRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_instance_refresh_error_mapper,
            request_options=request_options,
        )

    def complete_lifecycle_action(
        self,
        body: ActionCompleteLifecycleActionRequest | ActionCompleteLifecycleActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CompleteLifecycleActionErrorBody]:
        """Completes the lifecycle action for the specified token or instance with the specified result. This step is a
        part of the procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template
        or launch configuration with a user data script that runs while an instance is in a wait state due to a
        lifecycle hook. (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your
        Lambda function when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a
        notification target and an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The
        role allows Amazon EC2 Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook.
        Specify whether the hook is used when the instances launch or terminate. If you need more time, record the
        lifecycle action heartbeat to keep the instance in a wait state. If you finish before the timeout period ends,
        send a callback by using the CompleteLifecycleAction API call. For more information, see Complete a lifecycle
        action in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CompleteLifecycleAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCompleteLifecycleActionRequest | ActionCompleteLifecycleActionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=complete_lifecycle_action_error_mapper,
            request_options=request_options,
        )

    def create_or_update_tags(
        self,
        body: ActionCreateOrUpdateTagsRequest | ActionCreateOrUpdateTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateOrUpdateTagsErrorBody]:
        """Creates or updates tags for the specified Auto Scaling group. When you specify a tag with a key that already
        exists, the operation overwrites the previous tag definition, and you do not get an error message. For more
        information, see Tag Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateOrUpdateTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateOrUpdateTagsRequest | ActionCreateOrUpdateTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_or_update_tags_error_mapper,
            request_options=request_options,
        )

    def delete_tags(
        self,
        body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTagsErrorBody]:
        """Deletes the specified tags.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteTagsRequest | ActionDeleteTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_tags_error_mapper,
            request_options=request_options,
        )

    def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccountLimitsErrorBody]:
        """Describes the current Amazon EC2 Auto Scaling resource quotas for your account. When you establish an Amazon
        Web Services account, the account has initial quotas on the maximum number of Auto Scaling groups and launch
        configurations that you can create in a given Region. For more information, see Quotas for Amazon EC2 Auto
        Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAccountLimits"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_account_limits_error_mapper,
            request_options=request_options,
        )

    def describe_account_settings(
        self,
        body: ActionDescribeAccountSettingsRequest | ActionDescribeAccountSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccountSettingsErrorBody]:
        """Describes the current Amazon EC2 Auto Scaling account settings for your account. Account settings are a
        framework that allows you to enable or disable features for your account. The framework also gives you
        visibility into features that will be enforced by a given date, providing a time window to prepare for
        backwards-incompatible changes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAccountSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAccountSettingsRequest | ActionDescribeAccountSettingsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_account_settings_error_mapper,
            request_options=request_options,
        )

    def describe_adjustment_types(
        self,
        body: ActionDescribeAdjustmentTypesRequest | ActionDescribeAdjustmentTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAdjustmentTypesErrorBody]:
        """Describes the available adjustment types for step scaling and simple scaling policies. The following
        adjustment types are supported: ChangeInCapacity ExactCapacity PercentChangeInCapacity

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAdjustmentTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAdjustmentTypesRequest | ActionDescribeAdjustmentTypesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_adjustment_types_error_mapper,
            request_options=request_options,
        )

    def describe_auto_scaling_instances(
        self,
        body: ActionDescribeAutoScalingInstancesRequest | ActionDescribeAutoScalingInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAutoScalingInstancesErrorBody]:
        """Gets information about the Auto Scaling instances in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAutoScalingInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAutoScalingInstancesRequest | ActionDescribeAutoScalingInstancesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_auto_scaling_instances_error_mapper,
            request_options=request_options,
        )

    def describe_auto_scaling_notification_types(
        self,
        body: ActionDescribeAutoScalingNotificationTypesRequest | ActionDescribeAutoScalingNotificationTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAutoScalingNotificationTypesErrorBody]:
        """Describes the notification types that are supported by Amazon EC2 Auto Scaling.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAutoScalingNotificationTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeAutoScalingNotificationTypesRequest
                        | ActionDescribeAutoScalingNotificationTypesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_auto_scaling_notification_types_error_mapper,
            request_options=request_options,
        )

    def describe_instance_refreshes(
        self,
        body: ActionDescribeInstanceRefreshesRequest | ActionDescribeInstanceRefreshesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeInstanceRefreshesErrorBody]:
        """Gets information about the instance refreshes for the specified Auto Scaling group from the previous six
        weeks. This operation is part of the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update
        instances in your Auto Scaling group after you make configuration changes. To help you determine the status of
        an instance refresh, Amazon EC2 Auto Scaling returns information about the instance refreshes you previously
        initiated, including their status, start time, end time, the percentage of the instance refresh that is
        complete, and the number of instances remaining to update before the instance refresh is complete. If a rollback
        is initiated while an instance refresh is in progress, Amazon EC2 Auto Scaling also returns information about
        the rollback of the instance refresh.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceRefreshes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInstanceRefreshesRequest | ActionDescribeInstanceRefreshesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_instance_refreshes_error_mapper,
            request_options=request_options,
        )

    def describe_lifecycle_hook_types(
        self,
        body: ActionDescribeLifecycleHookTypesRequest | ActionDescribeLifecycleHookTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLifecycleHookTypesErrorBody]:
        """Describes the available types of lifecycle hooks. The following hook types are supported:
        autoscaling:EC2_INSTANCE_LAUNCHING autoscaling:EC2_INSTANCE_TERMINATING

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLifecycleHookTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLifecycleHookTypesRequest | ActionDescribeLifecycleHookTypesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_lifecycle_hook_types_error_mapper,
            request_options=request_options,
        )

    def describe_metric_collection_types(
        self,
        body: ActionDescribeMetricCollectionTypesRequest | ActionDescribeMetricCollectionTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetricCollectionTypesErrorBody]:
        """Describes the available CloudWatch metrics for Amazon EC2 Auto Scaling.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeMetricCollectionTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeMetricCollectionTypesRequest | ActionDescribeMetricCollectionTypesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_metric_collection_types_error_mapper,
            request_options=request_options,
        )

    def describe_scaling_activities(
        self,
        body: ActionDescribeScalingActivitiesRequest | ActionDescribeScalingActivitiesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeScalingActivitiesErrorBody]:
        """Gets information about the scaling activities in the account and Region. When scaling events occur, you see a
        record of the scaling activity in the scaling activities. For more information, see Verify a scaling activity
        for an Auto Scaling group in the Amazon EC2 Auto Scaling User Guide. If the scaling event succeeds, the value of
        the StatusCode element in the response is Successful. If an attempt to launch instances failed, the StatusCode
        value is Failed or Cancelled and the StatusMessage element in the response indicates the cause of the failure.
        For help interpreting the StatusMessage, see Troubleshooting Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeScalingActivities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeScalingActivitiesRequest | ActionDescribeScalingActivitiesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_scaling_activities_error_mapper,
            request_options=request_options,
        )

    def describe_scaling_plan_resources(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeScalingPlanResourcesErrorBody]:
        """Describes the scalable resources in the specified scaling plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeScalingPlanResources"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_scaling_plan_resources_error_mapper,
            request_options=request_options,
        )

    def describe_scaling_process_types(
        self,
        body: ActionDescribeScalingProcessTypesRequest | ActionDescribeScalingProcessTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeScalingProcessTypesErrorBody]:
        """Describes the scaling process types for use with the ResumeProcesses and SuspendProcesses APIs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeScalingProcessTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeScalingProcessTypesRequest | ActionDescribeScalingProcessTypesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_scaling_process_types_error_mapper,
            request_options=request_options,
        )

    def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTagsErrorBody]:
        """Describes the specified tags. You can use filters to limit the results. For example, you can query for the
        tags for a specific Auto Scaling group. You can specify multiple values for a filter. A tag must match at least
        one of the specified values for it to be included in the results. You can also specify multiple filters. The
        result includes information for a particular tag only if it matches all the filters. If there's no match, no
        special message is returned. For more information, see Tag Auto Scaling groups and instances in the Amazon EC2
        Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeTagsRequest | ActionDescribeTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_tags_error_mapper,
            request_options=request_options,
        )

    def describe_termination_policy_types(
        self,
        body: ActionDescribeTerminationPolicyTypesRequest | ActionDescribeTerminationPolicyTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTerminationPolicyTypesErrorBody]:
        """Describes the termination policies supported by Amazon EC2 Auto Scaling. For more information, see Configure
        termination policies for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTerminationPolicyTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTerminationPolicyTypesRequest | ActionDescribeTerminationPolicyTypesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_termination_policy_types_error_mapper,
            request_options=request_options,
        )

    def detach_instances(
        self,
        body: ActionDetachInstancesRequest | ActionDetachInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachInstancesErrorBody]:
        """Removes one or more instances from the specified Auto Scaling group. After the instances are detached, you
        can manage them independent of the Auto Scaling group. If you do not specify the option to decrement the desired
        capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are detached. If there is a
        Classic Load Balancer attached to the Auto Scaling group, the instances are deregistered from the load balancer.
        If there are target groups attached to the Auto Scaling group, the instances are deregistered from the target
        groups. For more information, see Detach or attach instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachInstancesRequest | ActionDetachInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_instances_error_mapper,
            request_options=request_options,
        )

    def disable_metrics_collection(
        self,
        body: ActionDisableMetricsCollectionRequest | ActionDisableMetricsCollectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableMetricsCollectionErrorBody]:
        """Disables group metrics collection for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableMetricsCollection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableMetricsCollectionRequest | ActionDisableMetricsCollectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_metrics_collection_error_mapper,
            request_options=request_options,
        )

    def enable_metrics_collection(
        self,
        body: ActionEnableMetricsCollectionRequest | ActionEnableMetricsCollectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableMetricsCollectionErrorBody]:
        """Enables group metrics collection for the specified Auto Scaling group. You can use these metrics to track
        changes in an Auto Scaling group and to set alarms on threshold values. You can view group metrics using the
        Amazon EC2 Auto Scaling console or the CloudWatch console. For more information, see Monitor CloudWatch metrics
        for your Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableMetricsCollection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableMetricsCollectionRequest | ActionEnableMetricsCollectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_metrics_collection_error_mapper,
            request_options=request_options,
        )

    def enter_standby(
        self,
        body: ActionEnterStandbyRequest | ActionEnterStandbyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnterStandbyErrorBody]:
        """Moves the specified instances into the standby state. If you choose to decrement the desired capacity of the
        Auto Scaling group, the instances can enter standby as long as the desired capacity of the Auto Scaling group
        after the instances are placed into standby is equal to or greater than the minimum capacity of the group. If
        you choose not to decrement the desired capacity of the Auto Scaling group, the Auto Scaling group launches new
        instances to replace the instances on standby. For more information, see Temporarily removing instances from
        your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnterStandby"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionEnterStandbyRequest | ActionEnterStandbyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enter_standby_error_mapper,
            request_options=request_options,
        )

    def exit_standby(
        self,
        body: ActionExitStandbyRequest | ActionExitStandbyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExitStandbyErrorBody]:
        """Moves the specified instances out of the standby state. After you put the instances back in service, the
        desired capacity is incremented. For more information, see Temporarily removing instances from your Auto Scaling
        group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExitStandby"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionExitStandbyRequest | ActionExitStandbyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=exit_standby_error_mapper,
            request_options=request_options,
        )

    def get_predictive_scaling_forecast(
        self,
        body: ActionGetPredictiveScalingForecastRequest | ActionGetPredictiveScalingForecastRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPredictiveScalingForecastErrorBody]:
        """Retrieves the forecast data for a predictive scaling policy. Load forecasts are predictions of the hourly
        load values using historical load data from CloudWatch and an analysis of historical trends. Capacity forecasts
        are represented as predicted values for the minimum capacity that is needed on an hourly basis, based on the
        hourly load forecast. A minimum of 24 hours of data is required to create the initial forecasts. However, having
        a full 14 days of historical data results in more accurate forecasts. For more information, see Predictive
        scaling for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetPredictiveScalingForecast"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetPredictiveScalingForecastRequest | ActionGetPredictiveScalingForecastRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_predictive_scaling_forecast_error_mapper,
            request_options=request_options,
        )

    def get_scaling_plan_resource_forecast_data(
        self,
        x_amz_target: XAmzTargetGetScalingPlanResourceForecastDataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetScalingPlanResourceForecastDataErrorBody]:
        """Retrieves the forecast data for a scalable resource. Capacity forecasts are represented as predicted values,
        or data points, that are calculated using historical data points from a specified CloudWatch load metric. Data
        points are available for up to 56 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetScalingPlanResourceForecastData"),
            headers=[
                param[XAmzTargetGetScalingPlanResourceForecastDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_scaling_plan_resource_forecast_data_error_mapper,
            request_options=request_options,
        )

    def launch_instances(
        self,
        body: ActionLaunchInstancesRequest | ActionLaunchInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, LaunchInstancesErrorBody]:
        """Launches a specified number of instances in an Auto Scaling group. Returns instance IDs and other details if
        launch is successful or error details if launch is unsuccessful.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=LaunchInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionLaunchInstancesRequest | ActionLaunchInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=launch_instances_error_mapper,
            request_options=request_options,
        )

    def put_account_setting(
        self,
        body: ActionPutAccountSettingRequest | ActionPutAccountSettingRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies an account setting for your account. You can use this operation to opt in or opt out of features
        provided through account settings when permitted. Account settings give you control over features that might
        have backwards-incompatible changes. When Amazon EC2 Auto Scaling introduces such changes, account settings
        allow you to test and adopt new features. Some account settings are enforced after a specified date. This means
        that after the enforcement date, you can no longer modify the setting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutAccountSetting"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutAccountSettingRequest | ActionPutAccountSettingRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def put_scaling_policy(
        self,
        body: ActionPutScalingPolicyRequest | ActionPutScalingPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutScalingPolicyErrorBody]:
        """Creates or updates a scaling policy for an Auto Scaling group. Scaling policies are used to scale an Auto
        Scaling group based on configurable metrics. If no policies are defined, the dynamic scaling and predictive
        scaling features are not used. For more information about using dynamic scaling, see Target tracking scaling
        policies and Step and simple scaling policies in the Amazon EC2 Auto Scaling User Guide. For more information
        about using predictive scaling, see Predictive scaling for Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide. You can view the scaling policies for an Auto Scaling group using the DescribePolicies API
        call. If you are no longer using a scaling policy, you can delete it by calling the DeletePolicy API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutScalingPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutScalingPolicyRequest | ActionPutScalingPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_scaling_policy_error_mapper,
            request_options=request_options,
        )

    def put_scheduled_update_group_action(
        self,
        body: ActionPutScheduledUpdateGroupActionRequest | ActionPutScheduledUpdateGroupActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutScheduledUpdateGroupActionErrorBody]:
        """Creates or updates a scheduled scaling action for an Auto Scaling group. For more information, see Scheduled
        scaling in the Amazon EC2 Auto Scaling User Guide. You can view the scheduled actions for an Auto Scaling group
        using the DescribeScheduledActions API call. If you are no longer using a scheduled action, you can delete it by
        calling the DeleteScheduledAction API. If you try to schedule your action in the past, Amazon EC2 Auto Scaling
        returns an error message.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutScheduledUpdateGroupAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPutScheduledUpdateGroupActionRequest | ActionPutScheduledUpdateGroupActionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_scheduled_update_group_action_error_mapper,
            request_options=request_options,
        )

    def record_lifecycle_action_heartbeat(
        self,
        body: ActionRecordLifecycleActionHeartbeatRequest | ActionRecordLifecycleActionHeartbeatRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RecordLifecycleActionHeartbeatErrorBody]:
        """Records a heartbeat for the lifecycle action associated with the specified token or instance. This extends
        the timeout by the length of time defined using the PutLifecycleHook API call. This step is a part of the
        procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch
        configuration with a user data script that runs while an instance is in a wait state due to a lifecycle hook.
        (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your Lambda function
        when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a notification target and
        an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2
        Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook. Specify whether the
        hook is used when the instances launch or terminate. If you need more time, record the lifecycle action
        heartbeat to keep the instance in a wait state. If you finish before the timeout period ends, send a callback by
        using the CompleteLifecycleAction API call. For more information, see Amazon EC2 Auto Scaling lifecycle hooks i

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RecordLifecycleActionHeartbeat"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRecordLifecycleActionHeartbeatRequest | ActionRecordLifecycleActionHeartbeatRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=record_lifecycle_action_heartbeat_error_mapper,
            request_options=request_options,
        )

    def resume_processes(
        self,
        body: ActionResumeProcessesRequest | ActionResumeProcessesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResumeProcessesErrorBody]:
        """Resumes the specified suspended auto scaling processes, or all suspended process, for the specified Auto
        Scaling group. For more information, see Suspend and resume Amazon EC2 Auto Scaling processes in the Amazon EC2
        Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResumeProcesses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionResumeProcessesRequest | ActionResumeProcessesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=resume_processes_error_mapper,
            request_options=request_options,
        )

    def rollback_instance_refresh(
        self,
        body: ActionRollbackInstanceRefreshRequest | ActionRollbackInstanceRefreshRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RollbackInstanceRefreshErrorBody]:
        """Cancels an instance refresh that is in progress and rolls back any changes that it made. Amazon EC2 Auto
        Scaling replaces any instances that were replaced during the instance refresh. This restores your Auto Scaling
        group to the configuration that it was using before the start of the instance refresh. This operation is part of
        the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling
        group after you make configuration changes. A rollback is not supported in the following situations: There is no
        desired configuration specified for the instance refresh. The Auto Scaling group has a launch template that uses
        an Amazon Web Services Systems Manager parameter instead of an AMI ID for the ImageId property. The Auto Scaling
        group uses the launch template's $Latest or $Default version. When you receive a successful response from this
        operation, Amazon EC2 Auto Scaling immediately begins replacing instances. You can check the status of this
        operation through the DescribeInstanceRefreshes API operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RollbackInstanceRefresh"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRollbackInstanceRefreshRequest | ActionRollbackInstanceRefreshRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=rollback_instance_refresh_error_mapper,
            request_options=request_options,
        )

    def set_desired_capacity(
        self,
        body: ActionSetDesiredCapacityRequest | ActionSetDesiredCapacityRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetDesiredCapacityErrorBody]:
        """Sets the size of the specified Auto Scaling group. If a scale-in activity occurs as a result of a new
        DesiredCapacity value that is lower than the current size of the group, the Auto Scaling group uses its
        termination policy to determine which instances to terminate. For more information, see Manual scaling in the
        Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetDesiredCapacity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetDesiredCapacityRequest | ActionSetDesiredCapacityRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_desired_capacity_error_mapper,
            request_options=request_options,
        )

    def set_instance_health(
        self,
        body: ActionSetInstanceHealthRequest | ActionSetInstanceHealthRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetInstanceHealthErrorBody]:
        """Sets the health status of the specified instance. For more information, see Set up a custom health check for
        your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetInstanceHealth"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetInstanceHealthRequest | ActionSetInstanceHealthRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_instance_health_error_mapper,
            request_options=request_options,
        )

    def set_instance_protection(
        self,
        body: ActionSetInstanceProtectionRequest | ActionSetInstanceProtectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetInstanceProtectionErrorBody]:
        """Updates the instance protection settings of the specified instances. This operation cannot be called on
        instances in a warm pool. For more information, see Use instance scale-in protection in the Amazon EC2 Auto
        Scaling User Guide. If you exceed your maximum limit of instance IDs, which is 50 per Auto Scaling group, the
        call fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetInstanceProtection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSetInstanceProtectionRequest | ActionSetInstanceProtectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_instance_protection_error_mapper,
            request_options=request_options,
        )

    def start_instance_refresh(
        self,
        body: ActionStartInstanceRefreshRequest | ActionStartInstanceRefreshRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartInstanceRefreshErrorBody]:
        """Starts an instance refresh. This operation is part of the instance refresh feature in Amazon EC2 Auto
        Scaling, which helps you update instances in your Auto Scaling group. This feature is helpful, for example, when
        you have a new AMI or a new user data script. You just need to create a new launch template that specifies the
        new AMI or user data script. Then start an instance refresh to immediately begin the process of updating
        instances in the group. If successful, the request's response contains a unique ID that you can use to track the
        progress of the instance refresh. To query its status, call the DescribeInstanceRefreshes API. To describe the
        instance refreshes that have already run, call the DescribeInstanceRefreshes API. To cancel an instance refresh
        that is in progress, use the CancelInstanceRefresh API. An instance refresh might fail for several reasons, such
        as EC2 launch failures, misconfigured health checks, or not ignoring or allowing the termination of instances
        that are in Standby state or protected from scale in. You can monitor for failed EC2 launches using the scaling
        activities. To find the scaling activities, call the DescribeScalingActivities API. If you enable

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartInstanceRefresh"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionStartInstanceRefreshRequest | ActionStartInstanceRefreshRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_instance_refresh_error_mapper,
            request_options=request_options,
        )

    def suspend_processes(
        self,
        body: ActionSuspendProcessesRequest | ActionSuspendProcessesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SuspendProcessesErrorBody]:
        """Suspends the specified auto scaling processes, or all processes, for the specified Auto Scaling group. If you
        suspend either the Launch or Terminate process types, it can prevent other process types from functioning
        properly. For more information, see Suspend and resume Amazon EC2 Auto Scaling processes in the Amazon EC2 Auto
        Scaling User Guide. To resume processes that have been suspended, call the ResumeProcesses API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SuspendProcesses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSuspendProcessesRequest | ActionSuspendProcessesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=suspend_processes_error_mapper,
            request_options=request_options,
        )

    def terminate_instance_in_auto_scaling_group(
        self,
        body: ActionTerminateInstanceInAutoScalingGroupRequest | ActionTerminateInstanceInAutoScalingGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TerminateInstanceInAutoScalingGroupErrorBody]:
        """Terminates the specified instance and optionally adjusts the desired group size. This operation cannot be
        called on instances in a warm pool. This call simply makes a termination request. The instances are not
        terminated immediately. When an instance is terminated, the instance status changes to terminated. You can't
        connect to or start an instance after you've terminated it. If you do not specify the option to decrement the
        desired capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are terminated. To
        terminate multiple instances in a single call, use the InstanceIds and AutoScalingGroupName parameters instead
        of InstanceId. When terminating multiple instances, the response populates Activities instead of Activity. By
        default, Amazon EC2 Auto Scaling balances instances across all Availability Zones. If you decrement the desired
        capacity, your Auto Scaling group can become unbalanced between Availability Zones. Amazon EC2 Auto Scaling
        tries to rebalance the group, and rebalancing might terminate instances in other zones. For more information,
        see Manual scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TerminateInstanceInAutoScalingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionTerminateInstanceInAutoScalingGroupRequest
                        | ActionTerminateInstanceInAutoScalingGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=terminate_instance_in_auto_scaling_group_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_instances(
        self,
        body: ActionAttachInstancesRequest | ActionAttachInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachInstancesErrorBody]:
        """Attaches one or more EC2 instances to the specified Auto Scaling group. When you attach instances, Amazon EC2
        Auto Scaling increases the desired capacity of the group by the number of instances being attached. If the
        number of instances being attached plus the desired capacity of the group exceeds the maximum size of the group,
        the operation fails. If there is a Classic Load Balancer attached to your Auto Scaling group, the instances are
        also registered with the load balancer. If there are target groups attached to your Auto Scaling group, the
        instances are also registered with the target groups. For more information, see Detach or attach instances in
        the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachInstancesRequest | ActionAttachInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_instances_error_mapper,
            request_options=request_options,
        )

    async def batch_put_scheduled_update_group_action(
        self,
        body: ActionBatchPutScheduledUpdateGroupActionRequest | ActionBatchPutScheduledUpdateGroupActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchPutScheduledUpdateGroupActionErrorBody]:
        """Creates or updates one or more scheduled scaling actions for an Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchPutScheduledUpdateGroupAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionBatchPutScheduledUpdateGroupActionRequest
                        | ActionBatchPutScheduledUpdateGroupActionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_put_scheduled_update_group_action_error_mapper,
            request_options=request_options,
        )

    async def cancel_instance_refresh(
        self,
        body: ActionCancelInstanceRefreshRequest | ActionCancelInstanceRefreshRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelInstanceRefreshErrorBody]:
        """Cancels an instance refresh or rollback that is in progress. If an instance refresh or rollback is not in
        progress, an ActiveInstanceRefreshNotFound error occurs. This operation is part of the instance refresh feature
        in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group after you make
        configuration changes. When you cancel an instance refresh, this does not roll back any changes that it made.
        Use the RollbackInstanceRefresh API to roll back instead.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelInstanceRefresh"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelInstanceRefreshRequest | ActionCancelInstanceRefreshRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_instance_refresh_error_mapper,
            request_options=request_options,
        )

    async def complete_lifecycle_action(
        self,
        body: ActionCompleteLifecycleActionRequest | ActionCompleteLifecycleActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CompleteLifecycleActionErrorBody]:
        """Completes the lifecycle action for the specified token or instance with the specified result. This step is a
        part of the procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template
        or launch configuration with a user data script that runs while an instance is in a wait state due to a
        lifecycle hook. (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your
        Lambda function when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a
        notification target and an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The
        role allows Amazon EC2 Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook.
        Specify whether the hook is used when the instances launch or terminate. If you need more time, record the
        lifecycle action heartbeat to keep the instance in a wait state. If you finish before the timeout period ends,
        send a callback by using the CompleteLifecycleAction API call. For more information, see Complete a lifecycle
        action in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CompleteLifecycleAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCompleteLifecycleActionRequest | ActionCompleteLifecycleActionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=complete_lifecycle_action_error_mapper,
            request_options=request_options,
        )

    async def create_or_update_tags(
        self,
        body: ActionCreateOrUpdateTagsRequest | ActionCreateOrUpdateTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateOrUpdateTagsErrorBody]:
        """Creates or updates tags for the specified Auto Scaling group. When you specify a tag with a key that already
        exists, the operation overwrites the previous tag definition, and you do not get an error message. For more
        information, see Tag Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateOrUpdateTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateOrUpdateTagsRequest | ActionCreateOrUpdateTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_or_update_tags_error_mapper,
            request_options=request_options,
        )

    async def delete_tags(
        self,
        body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTagsErrorBody]:
        """Deletes the specified tags.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteTagsRequest | ActionDeleteTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_tags_error_mapper,
            request_options=request_options,
        )

    async def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccountLimitsErrorBody]:
        """Describes the current Amazon EC2 Auto Scaling resource quotas for your account. When you establish an Amazon
        Web Services account, the account has initial quotas on the maximum number of Auto Scaling groups and launch
        configurations that you can create in a given Region. For more information, see Quotas for Amazon EC2 Auto
        Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAccountLimits"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_account_limits_error_mapper,
            request_options=request_options,
        )

    async def describe_account_settings(
        self,
        body: ActionDescribeAccountSettingsRequest | ActionDescribeAccountSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccountSettingsErrorBody]:
        """Describes the current Amazon EC2 Auto Scaling account settings for your account. Account settings are a
        framework that allows you to enable or disable features for your account. The framework also gives you
        visibility into features that will be enforced by a given date, providing a time window to prepare for
        backwards-incompatible changes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAccountSettings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAccountSettingsRequest | ActionDescribeAccountSettingsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_account_settings_error_mapper,
            request_options=request_options,
        )

    async def describe_adjustment_types(
        self,
        body: ActionDescribeAdjustmentTypesRequest | ActionDescribeAdjustmentTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAdjustmentTypesErrorBody]:
        """Describes the available adjustment types for step scaling and simple scaling policies. The following
        adjustment types are supported: ChangeInCapacity ExactCapacity PercentChangeInCapacity

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAdjustmentTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAdjustmentTypesRequest | ActionDescribeAdjustmentTypesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_adjustment_types_error_mapper,
            request_options=request_options,
        )

    async def describe_auto_scaling_instances(
        self,
        body: ActionDescribeAutoScalingInstancesRequest | ActionDescribeAutoScalingInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAutoScalingInstancesErrorBody]:
        """Gets information about the Auto Scaling instances in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAutoScalingInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAutoScalingInstancesRequest | ActionDescribeAutoScalingInstancesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_auto_scaling_instances_error_mapper,
            request_options=request_options,
        )

    async def describe_auto_scaling_notification_types(
        self,
        body: ActionDescribeAutoScalingNotificationTypesRequest | ActionDescribeAutoScalingNotificationTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAutoScalingNotificationTypesErrorBody]:
        """Describes the notification types that are supported by Amazon EC2 Auto Scaling.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAutoScalingNotificationTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeAutoScalingNotificationTypesRequest
                        | ActionDescribeAutoScalingNotificationTypesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_auto_scaling_notification_types_error_mapper,
            request_options=request_options,
        )

    async def describe_instance_refreshes(
        self,
        body: ActionDescribeInstanceRefreshesRequest | ActionDescribeInstanceRefreshesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeInstanceRefreshesErrorBody]:
        """Gets information about the instance refreshes for the specified Auto Scaling group from the previous six
        weeks. This operation is part of the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update
        instances in your Auto Scaling group after you make configuration changes. To help you determine the status of
        an instance refresh, Amazon EC2 Auto Scaling returns information about the instance refreshes you previously
        initiated, including their status, start time, end time, the percentage of the instance refresh that is
        complete, and the number of instances remaining to update before the instance refresh is complete. If a rollback
        is initiated while an instance refresh is in progress, Amazon EC2 Auto Scaling also returns information about
        the rollback of the instance refresh.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceRefreshes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInstanceRefreshesRequest | ActionDescribeInstanceRefreshesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_instance_refreshes_error_mapper,
            request_options=request_options,
        )

    async def describe_lifecycle_hook_types(
        self,
        body: ActionDescribeLifecycleHookTypesRequest | ActionDescribeLifecycleHookTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLifecycleHookTypesErrorBody]:
        """Describes the available types of lifecycle hooks. The following hook types are supported:
        autoscaling:EC2_INSTANCE_LAUNCHING autoscaling:EC2_INSTANCE_TERMINATING

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLifecycleHookTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLifecycleHookTypesRequest | ActionDescribeLifecycleHookTypesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_lifecycle_hook_types_error_mapper,
            request_options=request_options,
        )

    async def describe_metric_collection_types(
        self,
        body: ActionDescribeMetricCollectionTypesRequest | ActionDescribeMetricCollectionTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMetricCollectionTypesErrorBody]:
        """Describes the available CloudWatch metrics for Amazon EC2 Auto Scaling.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeMetricCollectionTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeMetricCollectionTypesRequest | ActionDescribeMetricCollectionTypesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_metric_collection_types_error_mapper,
            request_options=request_options,
        )

    async def describe_scaling_activities(
        self,
        body: ActionDescribeScalingActivitiesRequest | ActionDescribeScalingActivitiesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeScalingActivitiesErrorBody]:
        """Gets information about the scaling activities in the account and Region. When scaling events occur, you see a
        record of the scaling activity in the scaling activities. For more information, see Verify a scaling activity
        for an Auto Scaling group in the Amazon EC2 Auto Scaling User Guide. If the scaling event succeeds, the value of
        the StatusCode element in the response is Successful. If an attempt to launch instances failed, the StatusCode
        value is Failed or Cancelled and the StatusMessage element in the response indicates the cause of the failure.
        For help interpreting the StatusMessage, see Troubleshooting Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeScalingActivities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeScalingActivitiesRequest | ActionDescribeScalingActivitiesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_scaling_activities_error_mapper,
            request_options=request_options,
        )

    async def describe_scaling_plan_resources(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeScalingPlanResourcesErrorBody]:
        """Describes the scalable resources in the specified scaling plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeScalingPlanResources"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_scaling_plan_resources_error_mapper,
            request_options=request_options,
        )

    async def describe_scaling_process_types(
        self,
        body: ActionDescribeScalingProcessTypesRequest | ActionDescribeScalingProcessTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeScalingProcessTypesErrorBody]:
        """Describes the scaling process types for use with the ResumeProcesses and SuspendProcesses APIs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeScalingProcessTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeScalingProcessTypesRequest | ActionDescribeScalingProcessTypesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_scaling_process_types_error_mapper,
            request_options=request_options,
        )

    async def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTagsErrorBody]:
        """Describes the specified tags. You can use filters to limit the results. For example, you can query for the
        tags for a specific Auto Scaling group. You can specify multiple values for a filter. A tag must match at least
        one of the specified values for it to be included in the results. You can also specify multiple filters. The
        result includes information for a particular tag only if it matches all the filters. If there's no match, no
        special message is returned. For more information, see Tag Auto Scaling groups and instances in the Amazon EC2
        Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeTagsRequest | ActionDescribeTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_tags_error_mapper,
            request_options=request_options,
        )

    async def describe_termination_policy_types(
        self,
        body: ActionDescribeTerminationPolicyTypesRequest | ActionDescribeTerminationPolicyTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTerminationPolicyTypesErrorBody]:
        """Describes the termination policies supported by Amazon EC2 Auto Scaling. For more information, see Configure
        termination policies for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTerminationPolicyTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTerminationPolicyTypesRequest | ActionDescribeTerminationPolicyTypesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_termination_policy_types_error_mapper,
            request_options=request_options,
        )

    async def detach_instances(
        self,
        body: ActionDetachInstancesRequest | ActionDetachInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachInstancesErrorBody]:
        """Removes one or more instances from the specified Auto Scaling group. After the instances are detached, you
        can manage them independent of the Auto Scaling group. If you do not specify the option to decrement the desired
        capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are detached. If there is a
        Classic Load Balancer attached to the Auto Scaling group, the instances are deregistered from the load balancer.
        If there are target groups attached to the Auto Scaling group, the instances are deregistered from the target
        groups. For more information, see Detach or attach instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachInstancesRequest | ActionDetachInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_instances_error_mapper,
            request_options=request_options,
        )

    async def disable_metrics_collection(
        self,
        body: ActionDisableMetricsCollectionRequest | ActionDisableMetricsCollectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableMetricsCollectionErrorBody]:
        """Disables group metrics collection for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableMetricsCollection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableMetricsCollectionRequest | ActionDisableMetricsCollectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_metrics_collection_error_mapper,
            request_options=request_options,
        )

    async def enable_metrics_collection(
        self,
        body: ActionEnableMetricsCollectionRequest | ActionEnableMetricsCollectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableMetricsCollectionErrorBody]:
        """Enables group metrics collection for the specified Auto Scaling group. You can use these metrics to track
        changes in an Auto Scaling group and to set alarms on threshold values. You can view group metrics using the
        Amazon EC2 Auto Scaling console or the CloudWatch console. For more information, see Monitor CloudWatch metrics
        for your Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableMetricsCollection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableMetricsCollectionRequest | ActionEnableMetricsCollectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_metrics_collection_error_mapper,
            request_options=request_options,
        )

    async def enter_standby(
        self,
        body: ActionEnterStandbyRequest | ActionEnterStandbyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnterStandbyErrorBody]:
        """Moves the specified instances into the standby state. If you choose to decrement the desired capacity of the
        Auto Scaling group, the instances can enter standby as long as the desired capacity of the Auto Scaling group
        after the instances are placed into standby is equal to or greater than the minimum capacity of the group. If
        you choose not to decrement the desired capacity of the Auto Scaling group, the Auto Scaling group launches new
        instances to replace the instances on standby. For more information, see Temporarily removing instances from
        your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnterStandby"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionEnterStandbyRequest | ActionEnterStandbyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enter_standby_error_mapper,
            request_options=request_options,
        )

    async def exit_standby(
        self,
        body: ActionExitStandbyRequest | ActionExitStandbyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExitStandbyErrorBody]:
        """Moves the specified instances out of the standby state. After you put the instances back in service, the
        desired capacity is incremented. For more information, see Temporarily removing instances from your Auto Scaling
        group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExitStandby"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionExitStandbyRequest | ActionExitStandbyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=exit_standby_error_mapper,
            request_options=request_options,
        )

    async def get_predictive_scaling_forecast(
        self,
        body: ActionGetPredictiveScalingForecastRequest | ActionGetPredictiveScalingForecastRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPredictiveScalingForecastErrorBody]:
        """Retrieves the forecast data for a predictive scaling policy. Load forecasts are predictions of the hourly
        load values using historical load data from CloudWatch and an analysis of historical trends. Capacity forecasts
        are represented as predicted values for the minimum capacity that is needed on an hourly basis, based on the
        hourly load forecast. A minimum of 24 hours of data is required to create the initial forecasts. However, having
        a full 14 days of historical data results in more accurate forecasts. For more information, see Predictive
        scaling for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetPredictiveScalingForecast"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetPredictiveScalingForecastRequest | ActionGetPredictiveScalingForecastRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_predictive_scaling_forecast_error_mapper,
            request_options=request_options,
        )

    async def get_scaling_plan_resource_forecast_data(
        self,
        x_amz_target: XAmzTargetGetScalingPlanResourceForecastDataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetScalingPlanResourceForecastDataErrorBody]:
        """Retrieves the forecast data for a scalable resource. Capacity forecasts are represented as predicted values,
        or data points, that are calculated using historical data points from a specified CloudWatch load metric. Data
        points are available for up to 56 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetScalingPlanResourceForecastData"),
            headers=[
                param[XAmzTargetGetScalingPlanResourceForecastDataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_scaling_plan_resource_forecast_data_error_mapper,
            request_options=request_options,
        )

    async def launch_instances(
        self,
        body: ActionLaunchInstancesRequest | ActionLaunchInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, LaunchInstancesErrorBody]:
        """Launches a specified number of instances in an Auto Scaling group. Returns instance IDs and other details if
        launch is successful or error details if launch is unsuccessful.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=LaunchInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionLaunchInstancesRequest | ActionLaunchInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=launch_instances_error_mapper,
            request_options=request_options,
        )

    async def put_account_setting(
        self,
        body: ActionPutAccountSettingRequest | ActionPutAccountSettingRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies an account setting for your account. You can use this operation to opt in or opt out of features
        provided through account settings when permitted. Account settings give you control over features that might
        have backwards-incompatible changes. When Amazon EC2 Auto Scaling introduces such changes, account settings
        allow you to test and adopt new features. Some account settings are enforced after a specified date. This means
        that after the enforcement date, you can no longer modify the setting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutAccountSetting"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutAccountSettingRequest | ActionPutAccountSettingRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def put_scaling_policy(
        self,
        body: ActionPutScalingPolicyRequest | ActionPutScalingPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutScalingPolicyErrorBody]:
        """Creates or updates a scaling policy for an Auto Scaling group. Scaling policies are used to scale an Auto
        Scaling group based on configurable metrics. If no policies are defined, the dynamic scaling and predictive
        scaling features are not used. For more information about using dynamic scaling, see Target tracking scaling
        policies and Step and simple scaling policies in the Amazon EC2 Auto Scaling User Guide. For more information
        about using predictive scaling, see Predictive scaling for Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide. You can view the scaling policies for an Auto Scaling group using the DescribePolicies API
        call. If you are no longer using a scaling policy, you can delete it by calling the DeletePolicy API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutScalingPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutScalingPolicyRequest | ActionPutScalingPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_scaling_policy_error_mapper,
            request_options=request_options,
        )

    async def put_scheduled_update_group_action(
        self,
        body: ActionPutScheduledUpdateGroupActionRequest | ActionPutScheduledUpdateGroupActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutScheduledUpdateGroupActionErrorBody]:
        """Creates or updates a scheduled scaling action for an Auto Scaling group. For more information, see Scheduled
        scaling in the Amazon EC2 Auto Scaling User Guide. You can view the scheduled actions for an Auto Scaling group
        using the DescribeScheduledActions API call. If you are no longer using a scheduled action, you can delete it by
        calling the DeleteScheduledAction API. If you try to schedule your action in the past, Amazon EC2 Auto Scaling
        returns an error message.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutScheduledUpdateGroupAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPutScheduledUpdateGroupActionRequest | ActionPutScheduledUpdateGroupActionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_scheduled_update_group_action_error_mapper,
            request_options=request_options,
        )

    async def record_lifecycle_action_heartbeat(
        self,
        body: ActionRecordLifecycleActionHeartbeatRequest | ActionRecordLifecycleActionHeartbeatRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RecordLifecycleActionHeartbeatErrorBody]:
        """Records a heartbeat for the lifecycle action associated with the specified token or instance. This extends
        the timeout by the length of time defined using the PutLifecycleHook API call. This step is a part of the
        procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch
        configuration with a user data script that runs while an instance is in a wait state due to a lifecycle hook.
        (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your Lambda function
        when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a notification target and
        an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2
        Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook. Specify whether the
        hook is used when the instances launch or terminate. If you need more time, record the lifecycle action
        heartbeat to keep the instance in a wait state. If you finish before the timeout period ends, send a callback by
        using the CompleteLifecycleAction API call. For more information, see Amazon EC2 Auto Scaling lifecycle hooks i

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RecordLifecycleActionHeartbeat"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRecordLifecycleActionHeartbeatRequest | ActionRecordLifecycleActionHeartbeatRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=record_lifecycle_action_heartbeat_error_mapper,
            request_options=request_options,
        )

    async def resume_processes(
        self,
        body: ActionResumeProcessesRequest | ActionResumeProcessesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResumeProcessesErrorBody]:
        """Resumes the specified suspended auto scaling processes, or all suspended process, for the specified Auto
        Scaling group. For more information, see Suspend and resume Amazon EC2 Auto Scaling processes in the Amazon EC2
        Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResumeProcesses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionResumeProcessesRequest | ActionResumeProcessesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=resume_processes_error_mapper,
            request_options=request_options,
        )

    async def rollback_instance_refresh(
        self,
        body: ActionRollbackInstanceRefreshRequest | ActionRollbackInstanceRefreshRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RollbackInstanceRefreshErrorBody]:
        """Cancels an instance refresh that is in progress and rolls back any changes that it made. Amazon EC2 Auto
        Scaling replaces any instances that were replaced during the instance refresh. This restores your Auto Scaling
        group to the configuration that it was using before the start of the instance refresh. This operation is part of
        the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling
        group after you make configuration changes. A rollback is not supported in the following situations: There is no
        desired configuration specified for the instance refresh. The Auto Scaling group has a launch template that uses
        an Amazon Web Services Systems Manager parameter instead of an AMI ID for the ImageId property. The Auto Scaling
        group uses the launch template's $Latest or $Default version. When you receive a successful response from this
        operation, Amazon EC2 Auto Scaling immediately begins replacing instances. You can check the status of this
        operation through the DescribeInstanceRefreshes API operation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RollbackInstanceRefresh"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRollbackInstanceRefreshRequest | ActionRollbackInstanceRefreshRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=rollback_instance_refresh_error_mapper,
            request_options=request_options,
        )

    async def set_desired_capacity(
        self,
        body: ActionSetDesiredCapacityRequest | ActionSetDesiredCapacityRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetDesiredCapacityErrorBody]:
        """Sets the size of the specified Auto Scaling group. If a scale-in activity occurs as a result of a new
        DesiredCapacity value that is lower than the current size of the group, the Auto Scaling group uses its
        termination policy to determine which instances to terminate. For more information, see Manual scaling in the
        Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetDesiredCapacity"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetDesiredCapacityRequest | ActionSetDesiredCapacityRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_desired_capacity_error_mapper,
            request_options=request_options,
        )

    async def set_instance_health(
        self,
        body: ActionSetInstanceHealthRequest | ActionSetInstanceHealthRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetInstanceHealthErrorBody]:
        """Sets the health status of the specified instance. For more information, see Set up a custom health check for
        your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetInstanceHealth"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetInstanceHealthRequest | ActionSetInstanceHealthRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_instance_health_error_mapper,
            request_options=request_options,
        )

    async def set_instance_protection(
        self,
        body: ActionSetInstanceProtectionRequest | ActionSetInstanceProtectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetInstanceProtectionErrorBody]:
        """Updates the instance protection settings of the specified instances. This operation cannot be called on
        instances in a warm pool. For more information, see Use instance scale-in protection in the Amazon EC2 Auto
        Scaling User Guide. If you exceed your maximum limit of instance IDs, which is 50 per Auto Scaling group, the
        call fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetInstanceProtection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSetInstanceProtectionRequest | ActionSetInstanceProtectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_instance_protection_error_mapper,
            request_options=request_options,
        )

    async def start_instance_refresh(
        self,
        body: ActionStartInstanceRefreshRequest | ActionStartInstanceRefreshRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartInstanceRefreshErrorBody]:
        """Starts an instance refresh. This operation is part of the instance refresh feature in Amazon EC2 Auto
        Scaling, which helps you update instances in your Auto Scaling group. This feature is helpful, for example, when
        you have a new AMI or a new user data script. You just need to create a new launch template that specifies the
        new AMI or user data script. Then start an instance refresh to immediately begin the process of updating
        instances in the group. If successful, the request's response contains a unique ID that you can use to track the
        progress of the instance refresh. To query its status, call the DescribeInstanceRefreshes API. To describe the
        instance refreshes that have already run, call the DescribeInstanceRefreshes API. To cancel an instance refresh
        that is in progress, use the CancelInstanceRefresh API. An instance refresh might fail for several reasons, such
        as EC2 launch failures, misconfigured health checks, or not ignoring or allowing the termination of instances
        that are in Standby state or protected from scale in. You can monitor for failed EC2 launches using the scaling
        activities. To find the scaling activities, call the DescribeScalingActivities API. If you enable

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartInstanceRefresh"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionStartInstanceRefreshRequest | ActionStartInstanceRefreshRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_instance_refresh_error_mapper,
            request_options=request_options,
        )

    async def suspend_processes(
        self,
        body: ActionSuspendProcessesRequest | ActionSuspendProcessesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SuspendProcessesErrorBody]:
        """Suspends the specified auto scaling processes, or all processes, for the specified Auto Scaling group. If you
        suspend either the Launch or Terminate process types, it can prevent other process types from functioning
        properly. For more information, see Suspend and resume Amazon EC2 Auto Scaling processes in the Amazon EC2 Auto
        Scaling User Guide. To resume processes that have been suspended, call the ResumeProcesses API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SuspendProcesses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSuspendProcessesRequest | ActionSuspendProcessesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=suspend_processes_error_mapper,
            request_options=request_options,
        )

    async def terminate_instance_in_auto_scaling_group(
        self,
        body: ActionTerminateInstanceInAutoScalingGroupRequest | ActionTerminateInstanceInAutoScalingGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TerminateInstanceInAutoScalingGroupErrorBody]:
        """Terminates the specified instance and optionally adjusts the desired group size. This operation cannot be
        called on instances in a warm pool. This call simply makes a termination request. The instances are not
        terminated immediately. When an instance is terminated, the instance status changes to terminated. You can't
        connect to or start an instance after you've terminated it. If you do not specify the option to decrement the
        desired capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are terminated. To
        terminate multiple instances in a single call, use the InstanceIds and AutoScalingGroupName parameters instead
        of InstanceId. When terminating multiple instances, the response populates Activities instead of Activity. By
        default, Amazon EC2 Auto Scaling balances instances across all Availability Zones. If you decrement the desired
        capacity, your Auto Scaling group can become unbalanced between Availability Zones. Amazon EC2 Auto Scaling
        tries to rebalance the group, and rebalancing might terminate instances in other zones. For more information,
        see Manual scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TerminateInstanceInAutoScalingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionTerminateInstanceInAutoScalingGroupRequest
                        | ActionTerminateInstanceInAutoScalingGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=terminate_instance_in_auto_scaling_group_error_mapper,
            request_options=request_options,
        )
