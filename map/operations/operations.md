<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_ec2_auto_scaling/apis/operations.py` · 39 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.attach_instances

- **Route**: `POST /?Action=AttachInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_instances(body: ActionAttachInstancesRequest | ActionAttachInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachInstancesErrorBody]`
- **Error**: `AttachInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAttachInstancesRequest` | `amazon_ec2_auto_scaling/models/action_attach_instances_request.py` |
| `ActionAttachInstancesRequestDict` | `amazon_ec2_auto_scaling/models/action_attach_instances_request.py` |
| `AttachInstancesErrorBody` | `amazon_ec2_auto_scaling/errors/attach_instances_error.py` |

### client.operations.batch_put_scheduled_update_group_action

- **Route**: `POST /?Action=BatchPutScheduledUpdateGroupAction`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_put_scheduled_update_group_action(body: ActionBatchPutScheduledUpdateGroupActionRequest | ActionBatchPutScheduledUpdateGroupActionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchPutScheduledUpdateGroupActionErrorBody]`
- **Error**: `BatchPutScheduledUpdateGroupActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionBatchPutScheduledUpdateGroupActionRequest` | `amazon_ec2_auto_scaling/models/action_batch_put_scheduled_update_group_action_request.py` |
| `ActionBatchPutScheduledUpdateGroupActionRequestDict` | `amazon_ec2_auto_scaling/models/action_batch_put_scheduled_update_group_action_request.py` |
| `BatchPutScheduledUpdateGroupActionErrorBody` | `amazon_ec2_auto_scaling/errors/batch_put_scheduled_update_group_action_error.py` |

### client.operations.cancel_instance_refresh

- **Route**: `POST /?Action=CancelInstanceRefresh`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_instance_refresh(body: ActionCancelInstanceRefreshRequest | ActionCancelInstanceRefreshRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelInstanceRefreshErrorBody]`
- **Error**: `CancelInstanceRefreshErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCancelInstanceRefreshRequest` | `amazon_ec2_auto_scaling/models/action_cancel_instance_refresh_request.py` |
| `ActionCancelInstanceRefreshRequestDict` | `amazon_ec2_auto_scaling/models/action_cancel_instance_refresh_request.py` |
| `CancelInstanceRefreshErrorBody` | `amazon_ec2_auto_scaling/errors/cancel_instance_refresh_error.py` |

### client.operations.complete_lifecycle_action

- **Route**: `POST /?Action=CompleteLifecycleAction`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def complete_lifecycle_action(body: ActionCompleteLifecycleActionRequest | ActionCompleteLifecycleActionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CompleteLifecycleActionErrorBody]`
- **Error**: `CompleteLifecycleActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCompleteLifecycleActionRequest` | `amazon_ec2_auto_scaling/models/action_complete_lifecycle_action_request.py` |
| `ActionCompleteLifecycleActionRequestDict` | `amazon_ec2_auto_scaling/models/action_complete_lifecycle_action_request.py` |
| `CompleteLifecycleActionErrorBody` | `amazon_ec2_auto_scaling/errors/complete_lifecycle_action_error.py` |

### client.operations.create_or_update_tags

- **Route**: `POST /?Action=CreateOrUpdateTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_or_update_tags(body: ActionCreateOrUpdateTagsRequest | ActionCreateOrUpdateTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateOrUpdateTagsErrorBody]`
- **Error**: `CreateOrUpdateTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateOrUpdateTagsRequest` | `amazon_ec2_auto_scaling/models/action_create_or_update_tags_request.py` |
| `ActionCreateOrUpdateTagsRequestDict` | `amazon_ec2_auto_scaling/models/action_create_or_update_tags_request.py` |
| `CreateOrUpdateTagsErrorBody` | `amazon_ec2_auto_scaling/errors/create_or_update_tags_error.py` |

### client.operations.delete_tags

- **Route**: `POST /?Action=DeleteTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_tags(body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTagsErrorBody]`
- **Error**: `DeleteTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteTagsRequest` | `amazon_ec2_auto_scaling/models/action_delete_tags_request.py` |
| `ActionDeleteTagsRequestDict` | `amazon_ec2_auto_scaling/models/action_delete_tags_request.py` |
| `DeleteTagsErrorBody` | `amazon_ec2_auto_scaling/errors/delete_tags_error.py` |

### client.operations.describe_account_limits

- **Route**: `POST /?Action=DescribeAccountLimits`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_account_limits(body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAccountLimitsErrorBody]`
- **Error**: `DescribeAccountLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeAccountLimitsRequest` | `amazon_ec2_auto_scaling/models/action_describe_account_limits_request.py` |
| `ActionDescribeAccountLimitsRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_account_limits_request.py` |
| `DescribeAccountLimitsErrorBody` | `amazon_ec2_auto_scaling/errors/describe_account_limits_error.py` |

### client.operations.describe_account_settings

- **Route**: `POST /?Action=DescribeAccountSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_account_settings(body: ActionDescribeAccountSettingsRequest | ActionDescribeAccountSettingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAccountSettingsErrorBody]`
- **Error**: `DescribeAccountSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeAccountSettingsRequest` | `amazon_ec2_auto_scaling/models/action_describe_account_settings_request.py` |
| `ActionDescribeAccountSettingsRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_account_settings_request.py` |
| `DescribeAccountSettingsErrorBody` | `amazon_ec2_auto_scaling/errors/describe_account_settings_error.py` |

### client.operations.describe_adjustment_types

- **Route**: `POST /?Action=DescribeAdjustmentTypes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_adjustment_types(body: ActionDescribeAdjustmentTypesRequest | ActionDescribeAdjustmentTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAdjustmentTypesErrorBody]`
- **Error**: `DescribeAdjustmentTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeAdjustmentTypesRequest` | `amazon_ec2_auto_scaling/models/action_describe_adjustment_types_request.py` |
| `ActionDescribeAdjustmentTypesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_adjustment_types_request.py` |
| `DescribeAdjustmentTypesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_adjustment_types_error.py` |

### client.operations.describe_auto_scaling_instances

- **Route**: `POST /?Action=DescribeAutoScalingInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_auto_scaling_instances(body: ActionDescribeAutoScalingInstancesRequest | ActionDescribeAutoScalingInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAutoScalingInstancesErrorBody]`
- **Error**: `DescribeAutoScalingInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeAutoScalingInstancesRequest` | `amazon_ec2_auto_scaling/models/action_describe_auto_scaling_instances_request.py` |
| `ActionDescribeAutoScalingInstancesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_auto_scaling_instances_request.py` |
| `DescribeAutoScalingInstancesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_auto_scaling_instances_error.py` |

### client.operations.describe_auto_scaling_notification_types

- **Route**: `POST /?Action=DescribeAutoScalingNotificationTypes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_auto_scaling_notification_types(body: ActionDescribeAutoScalingNotificationTypesRequest | ActionDescribeAutoScalingNotificationTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAutoScalingNotificationTypesErrorBody]`
- **Error**: `DescribeAutoScalingNotificationTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeAutoScalingNotificationTypesRequest` | `amazon_ec2_auto_scaling/models/action_describe_auto_scaling_notification_types_request.py` |
| `ActionDescribeAutoScalingNotificationTypesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_auto_scaling_notification_types_request.py` |
| `DescribeAutoScalingNotificationTypesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_auto_scaling_notification_types_error.py` |

### client.operations.describe_instance_refreshes

- **Route**: `POST /?Action=DescribeInstanceRefreshes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_refreshes(body: ActionDescribeInstanceRefreshesRequest | ActionDescribeInstanceRefreshesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeInstanceRefreshesErrorBody]`
- **Error**: `DescribeInstanceRefreshesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceRefreshesRequest` | `amazon_ec2_auto_scaling/models/action_describe_instance_refreshes_request.py` |
| `ActionDescribeInstanceRefreshesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_instance_refreshes_request.py` |
| `DescribeInstanceRefreshesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_instance_refreshes_error.py` |

### client.operations.describe_lifecycle_hook_types

- **Route**: `POST /?Action=DescribeLifecycleHookTypes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_lifecycle_hook_types(body: ActionDescribeLifecycleHookTypesRequest | ActionDescribeLifecycleHookTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLifecycleHookTypesErrorBody]`
- **Error**: `DescribeLifecycleHookTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeLifecycleHookTypesRequest` | `amazon_ec2_auto_scaling/models/action_describe_lifecycle_hook_types_request.py` |
| `ActionDescribeLifecycleHookTypesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_lifecycle_hook_types_request.py` |
| `DescribeLifecycleHookTypesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_lifecycle_hook_types_error.py` |

### client.operations.describe_metric_collection_types

- **Route**: `POST /?Action=DescribeMetricCollectionTypes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_metric_collection_types(body: ActionDescribeMetricCollectionTypesRequest | ActionDescribeMetricCollectionTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMetricCollectionTypesErrorBody]`
- **Error**: `DescribeMetricCollectionTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeMetricCollectionTypesRequest` | `amazon_ec2_auto_scaling/models/action_describe_metric_collection_types_request.py` |
| `ActionDescribeMetricCollectionTypesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_metric_collection_types_request.py` |
| `DescribeMetricCollectionTypesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_metric_collection_types_error.py` |

### client.operations.describe_scaling_activities

- **Route**: `POST /?Action=DescribeScalingActivities`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_scaling_activities(body: ActionDescribeScalingActivitiesRequest | ActionDescribeScalingActivitiesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeScalingActivitiesErrorBody]`
- **Error**: `DescribeScalingActivitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeScalingActivitiesRequest` | `amazon_ec2_auto_scaling/models/action_describe_scaling_activities_request.py` |
| `ActionDescribeScalingActivitiesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_scaling_activities_request.py` |
| `DescribeScalingActivitiesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_scaling_activities_error.py` |

### client.operations.describe_scaling_plan_resources

- **Route**: `POST /#DescribeScalingPlanResources`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_scaling_plan_resources(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeScalingPlanResourcesErrorBody]`
- **Error**: `DescribeScalingPlanResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_ec2_auto_scaling/models/enums/x_amz_target.py` |
| `DescribeScalingPlanResourcesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_scaling_plan_resources_error.py` |

### client.operations.describe_scaling_process_types

- **Route**: `POST /?Action=DescribeScalingProcessTypes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_scaling_process_types(body: ActionDescribeScalingProcessTypesRequest | ActionDescribeScalingProcessTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeScalingProcessTypesErrorBody]`
- **Error**: `DescribeScalingProcessTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeScalingProcessTypesRequest` | `amazon_ec2_auto_scaling/models/action_describe_scaling_process_types_request.py` |
| `ActionDescribeScalingProcessTypesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_scaling_process_types_request.py` |
| `DescribeScalingProcessTypesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_scaling_process_types_error.py` |

### client.operations.describe_tags

- **Route**: `POST /?Action=DescribeTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_tags(body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTagsErrorBody]`
- **Error**: `DescribeTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTagsRequest` | `amazon_ec2_auto_scaling/models/action_describe_tags_request.py` |
| `ActionDescribeTagsRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_tags_request.py` |
| `DescribeTagsErrorBody` | `amazon_ec2_auto_scaling/errors/describe_tags_error.py` |

### client.operations.describe_termination_policy_types

- **Route**: `POST /?Action=DescribeTerminationPolicyTypes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_termination_policy_types(body: ActionDescribeTerminationPolicyTypesRequest | ActionDescribeTerminationPolicyTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTerminationPolicyTypesErrorBody]`
- **Error**: `DescribeTerminationPolicyTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTerminationPolicyTypesRequest` | `amazon_ec2_auto_scaling/models/action_describe_termination_policy_types_request.py` |
| `ActionDescribeTerminationPolicyTypesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_termination_policy_types_request.py` |
| `DescribeTerminationPolicyTypesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_termination_policy_types_error.py` |

### client.operations.detach_instances

- **Route**: `POST /?Action=DetachInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_instances(body: ActionDetachInstancesRequest | ActionDetachInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachInstancesErrorBody]`
- **Error**: `DetachInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetachInstancesRequest` | `amazon_ec2_auto_scaling/models/action_detach_instances_request.py` |
| `ActionDetachInstancesRequestDict` | `amazon_ec2_auto_scaling/models/action_detach_instances_request.py` |
| `DetachInstancesErrorBody` | `amazon_ec2_auto_scaling/errors/detach_instances_error.py` |

### client.operations.disable_metrics_collection

- **Route**: `POST /?Action=DisableMetricsCollection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_metrics_collection(body: ActionDisableMetricsCollectionRequest | ActionDisableMetricsCollectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableMetricsCollectionErrorBody]`
- **Error**: `DisableMetricsCollectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDisableMetricsCollectionRequest` | `amazon_ec2_auto_scaling/models/action_disable_metrics_collection_request.py` |
| `ActionDisableMetricsCollectionRequestDict` | `amazon_ec2_auto_scaling/models/action_disable_metrics_collection_request.py` |
| `DisableMetricsCollectionErrorBody` | `amazon_ec2_auto_scaling/errors/disable_metrics_collection_error.py` |

### client.operations.enable_metrics_collection

- **Route**: `POST /?Action=EnableMetricsCollection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_metrics_collection(body: ActionEnableMetricsCollectionRequest | ActionEnableMetricsCollectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableMetricsCollectionErrorBody]`
- **Error**: `EnableMetricsCollectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionEnableMetricsCollectionRequest` | `amazon_ec2_auto_scaling/models/action_enable_metrics_collection_request.py` |
| `ActionEnableMetricsCollectionRequestDict` | `amazon_ec2_auto_scaling/models/action_enable_metrics_collection_request.py` |
| `EnableMetricsCollectionErrorBody` | `amazon_ec2_auto_scaling/errors/enable_metrics_collection_error.py` |

### client.operations.enter_standby

- **Route**: `POST /?Action=EnterStandby`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enter_standby(body: ActionEnterStandbyRequest | ActionEnterStandbyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnterStandbyErrorBody]`
- **Error**: `EnterStandbyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionEnterStandbyRequest` | `amazon_ec2_auto_scaling/models/action_enter_standby_request.py` |
| `ActionEnterStandbyRequestDict` | `amazon_ec2_auto_scaling/models/action_enter_standby_request.py` |
| `EnterStandbyErrorBody` | `amazon_ec2_auto_scaling/errors/enter_standby_error.py` |

### client.operations.exit_standby

- **Route**: `POST /?Action=ExitStandby`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def exit_standby(body: ActionExitStandbyRequest | ActionExitStandbyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExitStandbyErrorBody]`
- **Error**: `ExitStandbyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionExitStandbyRequest` | `amazon_ec2_auto_scaling/models/action_exit_standby_request.py` |
| `ActionExitStandbyRequestDict` | `amazon_ec2_auto_scaling/models/action_exit_standby_request.py` |
| `ExitStandbyErrorBody` | `amazon_ec2_auto_scaling/errors/exit_standby_error.py` |

### client.operations.get_predictive_scaling_forecast

- **Route**: `POST /?Action=GetPredictiveScalingForecast`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_predictive_scaling_forecast(body: ActionGetPredictiveScalingForecastRequest | ActionGetPredictiveScalingForecastRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPredictiveScalingForecastErrorBody]`
- **Error**: `GetPredictiveScalingForecastErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetPredictiveScalingForecastRequest` | `amazon_ec2_auto_scaling/models/action_get_predictive_scaling_forecast_request.py` |
| `ActionGetPredictiveScalingForecastRequestDict` | `amazon_ec2_auto_scaling/models/action_get_predictive_scaling_forecast_request.py` |
| `GetPredictiveScalingForecastErrorBody` | `amazon_ec2_auto_scaling/errors/get_predictive_scaling_forecast_error.py` |

### client.operations.get_scaling_plan_resource_forecast_data

- **Route**: `POST /#GetScalingPlanResourceForecastData`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_scaling_plan_resource_forecast_data(x_amz_target: XAmzTargetGetScalingPlanResourceForecastDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetScalingPlanResourceForecastDataErrorBody]`
- **Error**: `GetScalingPlanResourceForecastDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetScalingPlanResourceForecastDataOrStr` | `amazon_ec2_auto_scaling/models/enums/x_amz_target_get_scaling_plan_resource_forecast_data.py` |
| `GetScalingPlanResourceForecastDataErrorBody` | `amazon_ec2_auto_scaling/errors/get_scaling_plan_resource_forecast_data_error.py` |

### client.operations.launch_instances

- **Route**: `POST /?Action=LaunchInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def launch_instances(body: ActionLaunchInstancesRequest | ActionLaunchInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, LaunchInstancesErrorBody]`
- **Error**: `LaunchInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionLaunchInstancesRequest` | `amazon_ec2_auto_scaling/models/action_launch_instances_request.py` |
| `ActionLaunchInstancesRequestDict` | `amazon_ec2_auto_scaling/models/action_launch_instances_request.py` |
| `LaunchInstancesErrorBody` | `amazon_ec2_auto_scaling/errors/launch_instances_error.py` |

### client.operations.put_account_setting

- **Route**: `POST /?Action=PutAccountSetting`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_account_setting(body: ActionPutAccountSettingRequest | ActionPutAccountSettingRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionPutAccountSettingRequest` | `amazon_ec2_auto_scaling/models/action_put_account_setting_request.py` |
| `ActionPutAccountSettingRequestDict` | `amazon_ec2_auto_scaling/models/action_put_account_setting_request.py` |

### client.operations.put_scaling_policy

- **Route**: `POST /?Action=PutScalingPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_scaling_policy(body: ActionPutScalingPolicyRequest | ActionPutScalingPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutScalingPolicyErrorBody]`
- **Error**: `PutScalingPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutScalingPolicyRequest` | `amazon_ec2_auto_scaling/models/action_put_scaling_policy_request.py` |
| `ActionPutScalingPolicyRequestDict` | `amazon_ec2_auto_scaling/models/action_put_scaling_policy_request.py` |
| `PutScalingPolicyErrorBody` | `amazon_ec2_auto_scaling/errors/put_scaling_policy_error.py` |

### client.operations.put_scheduled_update_group_action

- **Route**: `POST /?Action=PutScheduledUpdateGroupAction`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_scheduled_update_group_action(body: ActionPutScheduledUpdateGroupActionRequest | ActionPutScheduledUpdateGroupActionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutScheduledUpdateGroupActionErrorBody]`
- **Error**: `PutScheduledUpdateGroupActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutScheduledUpdateGroupActionRequest` | `amazon_ec2_auto_scaling/models/action_put_scheduled_update_group_action_request.py` |
| `ActionPutScheduledUpdateGroupActionRequestDict` | `amazon_ec2_auto_scaling/models/action_put_scheduled_update_group_action_request.py` |
| `PutScheduledUpdateGroupActionErrorBody` | `amazon_ec2_auto_scaling/errors/put_scheduled_update_group_action_error.py` |

### client.operations.record_lifecycle_action_heartbeat

- **Route**: `POST /?Action=RecordLifecycleActionHeartbeat`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def record_lifecycle_action_heartbeat(body: ActionRecordLifecycleActionHeartbeatRequest | ActionRecordLifecycleActionHeartbeatRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RecordLifecycleActionHeartbeatErrorBody]`
- **Error**: `RecordLifecycleActionHeartbeatErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRecordLifecycleActionHeartbeatRequest` | `amazon_ec2_auto_scaling/models/action_record_lifecycle_action_heartbeat_request.py` |
| `ActionRecordLifecycleActionHeartbeatRequestDict` | `amazon_ec2_auto_scaling/models/action_record_lifecycle_action_heartbeat_request.py` |
| `RecordLifecycleActionHeartbeatErrorBody` | `amazon_ec2_auto_scaling/errors/record_lifecycle_action_heartbeat_error.py` |

### client.operations.resume_processes

- **Route**: `POST /?Action=ResumeProcesses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def resume_processes(body: ActionResumeProcessesRequest | ActionResumeProcessesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResumeProcessesErrorBody]`
- **Error**: `ResumeProcessesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionResumeProcessesRequest` | `amazon_ec2_auto_scaling/models/action_resume_processes_request.py` |
| `ActionResumeProcessesRequestDict` | `amazon_ec2_auto_scaling/models/action_resume_processes_request.py` |
| `ResumeProcessesErrorBody` | `amazon_ec2_auto_scaling/errors/resume_processes_error.py` |

### client.operations.rollback_instance_refresh

- **Route**: `POST /?Action=RollbackInstanceRefresh`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def rollback_instance_refresh(body: ActionRollbackInstanceRefreshRequest | ActionRollbackInstanceRefreshRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RollbackInstanceRefreshErrorBody]`
- **Error**: `RollbackInstanceRefreshErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRollbackInstanceRefreshRequest` | `amazon_ec2_auto_scaling/models/action_rollback_instance_refresh_request.py` |
| `ActionRollbackInstanceRefreshRequestDict` | `amazon_ec2_auto_scaling/models/action_rollback_instance_refresh_request.py` |
| `RollbackInstanceRefreshErrorBody` | `amazon_ec2_auto_scaling/errors/rollback_instance_refresh_error.py` |

### client.operations.set_desired_capacity

- **Route**: `POST /?Action=SetDesiredCapacity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_desired_capacity(body: ActionSetDesiredCapacityRequest | ActionSetDesiredCapacityRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetDesiredCapacityErrorBody]`
- **Error**: `SetDesiredCapacityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetDesiredCapacityRequest` | `amazon_ec2_auto_scaling/models/action_set_desired_capacity_request.py` |
| `ActionSetDesiredCapacityRequestDict` | `amazon_ec2_auto_scaling/models/action_set_desired_capacity_request.py` |
| `SetDesiredCapacityErrorBody` | `amazon_ec2_auto_scaling/errors/set_desired_capacity_error.py` |

### client.operations.set_instance_health

- **Route**: `POST /?Action=SetInstanceHealth`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_instance_health(body: ActionSetInstanceHealthRequest | ActionSetInstanceHealthRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetInstanceHealthErrorBody]`
- **Error**: `SetInstanceHealthErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetInstanceHealthRequest` | `amazon_ec2_auto_scaling/models/action_set_instance_health_request.py` |
| `ActionSetInstanceHealthRequestDict` | `amazon_ec2_auto_scaling/models/action_set_instance_health_request.py` |
| `SetInstanceHealthErrorBody` | `amazon_ec2_auto_scaling/errors/set_instance_health_error.py` |

### client.operations.set_instance_protection

- **Route**: `POST /?Action=SetInstanceProtection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_instance_protection(body: ActionSetInstanceProtectionRequest | ActionSetInstanceProtectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetInstanceProtectionErrorBody]`
- **Error**: `SetInstanceProtectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetInstanceProtectionRequest` | `amazon_ec2_auto_scaling/models/action_set_instance_protection_request.py` |
| `ActionSetInstanceProtectionRequestDict` | `amazon_ec2_auto_scaling/models/action_set_instance_protection_request.py` |
| `SetInstanceProtectionErrorBody` | `amazon_ec2_auto_scaling/errors/set_instance_protection_error.py` |

### client.operations.start_instance_refresh

- **Route**: `POST /?Action=StartInstanceRefresh`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_instance_refresh(body: ActionStartInstanceRefreshRequest | ActionStartInstanceRefreshRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartInstanceRefreshErrorBody]`
- **Error**: `StartInstanceRefreshErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionStartInstanceRefreshRequest` | `amazon_ec2_auto_scaling/models/action_start_instance_refresh_request.py` |
| `ActionStartInstanceRefreshRequestDict` | `amazon_ec2_auto_scaling/models/action_start_instance_refresh_request.py` |
| `StartInstanceRefreshErrorBody` | `amazon_ec2_auto_scaling/errors/start_instance_refresh_error.py` |

### client.operations.suspend_processes

- **Route**: `POST /?Action=SuspendProcesses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def suspend_processes(body: ActionSuspendProcessesRequest | ActionSuspendProcessesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SuspendProcessesErrorBody]`
- **Error**: `SuspendProcessesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSuspendProcessesRequest` | `amazon_ec2_auto_scaling/models/action_suspend_processes_request.py` |
| `ActionSuspendProcessesRequestDict` | `amazon_ec2_auto_scaling/models/action_suspend_processes_request.py` |
| `SuspendProcessesErrorBody` | `amazon_ec2_auto_scaling/errors/suspend_processes_error.py` |

### client.operations.terminate_instance_in_auto_scaling_group

- **Route**: `POST /?Action=TerminateInstanceInAutoScalingGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def terminate_instance_in_auto_scaling_group(body: ActionTerminateInstanceInAutoScalingGroupRequest | ActionTerminateInstanceInAutoScalingGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TerminateInstanceInAutoScalingGroupErrorBody]`
- **Error**: `TerminateInstanceInAutoScalingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTerminateInstanceInAutoScalingGroupRequest` | `amazon_ec2_auto_scaling/models/action_terminate_instance_in_auto_scaling_group_request.py` |
| `ActionTerminateInstanceInAutoScalingGroupRequestDict` | `amazon_ec2_auto_scaling/models/action_terminate_instance_in_auto_scaling_group_request.py` |
| `TerminateInstanceInAutoScalingGroupErrorBody` | `amazon_ec2_auto_scaling/errors/terminate_instance_in_auto_scaling_group_error.py` |

