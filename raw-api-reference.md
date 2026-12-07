# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonEc2AutoScalingClient](amazon_ec2_auto_scaling/client.py)

## AutoScalingGroupApi

> Source: [AutoScalingGroupApi](amazon_ec2_auto_scaling/apis/auto_scaling_group_api.py)

<details>
<summary><code>def create_auto_scaling_group(body: ActionCreateAutoScalingGroupRequest | ActionCreateAutoScalingGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAutoScalingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

We strongly recommend using a launch template when calling this operation to ensure full functionality for Amazon EC2 Auto Scaling and Amazon EC2. Creates an Auto Scaling group with the specified name and attributes. If you exceed your maximum limit of Auto Scaling groups, the call fails. To query this limit, call the DescribeAccountLimits API. For information about updating this limit, see Quotas for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. If you're new to Amazon EC2 Auto Scaling, see the introductory tutorials in Get started with Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. Every Auto Scaling group has three size properties (DesiredCapacity, MaxSize, and MinSize). Usually, you set these sizes based on a specific number of instances. However, if you configure a mixed instances policy that defines weights for the instance types, you must specify these sizes with the same units that you use for weighting instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.auto_scaling_group_api.with_raw_response.create_auto_scaling_group(
    ActionCreateAutoScalingGroupRequest(auto_scaling_group_name="some example string", min_size=1, max_size=1)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAutoScalingGroupErrorBody
```

**Async**

```python
result = await async_client.auto_scaling_group_api.with_raw_response.create_auto_scaling_group(
    ActionCreateAutoScalingGroupRequest(auto_scaling_group_name="some example string", min_size=1, max_size=1)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAutoScalingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateAutoScalingGroupRequest](amazon_ec2_auto_scaling/models/action_create_auto_scaling_group_request.py) \| [ActionCreateAutoScalingGroupRequestDict](amazon_ec2_auto_scaling/models/action_create_auto_scaling_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [CreateAutoScalingGroupErrorBody](amazon_ec2_auto_scaling/errors/create_auto_scaling_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAutoScalingGroupErrorBody](amazon_ec2_auto_scaling/errors/create_auto_scaling_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_auto_scaling_group(body: ActionDeleteAutoScalingGroupRequest | ActionDeleteAutoScalingGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAutoScalingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified Auto Scaling group. If the group has instances or scaling activities in progress, you must specify the option to force the deletion in order for it to succeed. The force delete operation will also terminate the EC2 instances. If the group has a warm pool, the force delete option also deletes the warm pool. To remove instances from the Auto Scaling group before deleting it, call the DetachInstances API with the list of instances and the option to decrement the desired capacity. This ensures that Amazon EC2 Auto Scaling does not launch replacement instances. To terminate all instances before deleting the Auto Scaling group, call the UpdateAutoScalingGroup API and set the minimum size and desired capacity of the Auto Scaling group to zero. If the group has scaling policies, deleting the group deletes the policies, the underlying alarm actions, and any alarm that no longer has an associated action. For more information, see Delete your Auto Scaling infrastructure in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.auto_scaling_group_api.with_raw_response.delete_auto_scaling_group(
    ActionDeleteAutoScalingGroupRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAutoScalingGroupErrorBody
```

**Async**

```python
result = await async_client.auto_scaling_group_api.with_raw_response.delete_auto_scaling_group(
    ActionDeleteAutoScalingGroupRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAutoScalingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteAutoScalingGroupRequest](amazon_ec2_auto_scaling/models/action_delete_auto_scaling_group_request.py) \| [ActionDeleteAutoScalingGroupRequestDict](amazon_ec2_auto_scaling/models/action_delete_auto_scaling_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DeleteAutoScalingGroupErrorBody](amazon_ec2_auto_scaling/errors/delete_auto_scaling_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAutoScalingGroupErrorBody](amazon_ec2_auto_scaling/errors/delete_auto_scaling_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_auto_scaling_groups(body: ActionDescribeAutoScalingGroupsRequest | ActionDescribeAutoScalingGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAutoScalingGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the Auto Scaling groups in the account and Region. If you specify Auto Scaling group names, the output includes information for only the specified Auto Scaling groups. If you specify filters, the output includes information for only those Auto Scaling groups that meet the filter criteria. If you do not specify group names or filters, the output includes information for all Auto Scaling groups. This operation also returns information about instances in Auto Scaling groups. To retrieve information about the instances in a warm pool, you must call the DescribeWarmPool API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.auto_scaling_group_api.with_raw_response.describe_auto_scaling_groups(
    ActionDescribeAutoScalingGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAutoScalingGroupsErrorBody
```

**Async**

```python
result = await async_client.auto_scaling_group_api.with_raw_response.describe_auto_scaling_groups(
    ActionDescribeAutoScalingGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAutoScalingGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeAutoScalingGroupsRequest](amazon_ec2_auto_scaling/models/action_describe_auto_scaling_groups_request.py) \| [ActionDescribeAutoScalingGroupsRequestDict](amazon_ec2_auto_scaling/models/action_describe_auto_scaling_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeAutoScalingGroupsErrorBody](amazon_ec2_auto_scaling/errors/describe_auto_scaling_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAutoScalingGroupsErrorBody](amazon_ec2_auto_scaling/errors/describe_auto_scaling_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_auto_scaling_group(body: ActionUpdateAutoScalingGroupRequest | ActionUpdateAutoScalingGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAutoScalingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

We strongly recommend that all Auto Scaling groups use launch templates to ensure full functionality for Amazon EC2 Auto Scaling and Amazon EC2. Updates the configuration for the specified Auto Scaling group. To update an Auto Scaling group, specify the name of the group and the property that you want to change. Any properties that you don't specify are not changed by this update request. The new settings take effect on any scaling activities after this call returns. If you associate a new launch configuration or template with an Auto Scaling group, all new instances will get the updated configuration. Existing instances continue to run with the configuration that they were originally launched with. When you update a group to specify a mixed instances policy instead of a launch configuration or template, existing instances may be replaced to match the new purchasing options that you specified in the policy. For example, if the group currently has 100% On-Demand capacity and the policy specifies 50% Spot capacity, this means that half of your instances will be gradually terminated and relaunched as Spot Instances. When replacing instances, Amazon EC2 Auto Scaling launches new instan

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.auto_scaling_group_api.with_raw_response.update_auto_scaling_group(
    ActionUpdateAutoScalingGroupRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAutoScalingGroupErrorBody
```

**Async**

```python
result = await async_client.auto_scaling_group_api.with_raw_response.update_auto_scaling_group(
    ActionUpdateAutoScalingGroupRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAutoScalingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateAutoScalingGroupRequest](amazon_ec2_auto_scaling/models/action_update_auto_scaling_group_request.py) \| [ActionUpdateAutoScalingGroupRequestDict](amazon_ec2_auto_scaling/models/action_update_auto_scaling_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [UpdateAutoScalingGroupErrorBody](amazon_ec2_auto_scaling/errors/update_auto_scaling_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAutoScalingGroupErrorBody](amazon_ec2_auto_scaling/errors/update_auto_scaling_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LaunchConfigurationApi

> Source: [LaunchConfigurationApi](amazon_ec2_auto_scaling/apis/launch_configuration_api.py)

<details>
<summary><code>def create_launch_configuration(body: ActionCreateLaunchConfigurationRequest | ActionCreateLaunchConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLaunchConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a launch configuration. If you exceed your maximum limit of launch configurations, the call fails. To query this limit, call the DescribeAccountLimits API. For information about updating this limit, see Quotas for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. For more information, see Launch configurations in the Amazon EC2 Auto Scaling User Guide. Amazon EC2 Auto Scaling configures instances launched as part of an Auto Scaling group using either a launch template or a launch configuration. We strongly recommend that you do not use launch configurations. They do not provide full functionality for Amazon EC2 Auto Scaling or Amazon EC2. For information about using launch templates, see Launch templates in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.launch_configuration_api.with_raw_response.create_launch_configuration(
    ActionCreateLaunchConfigurationRequest(launch_configuration_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLaunchConfigurationErrorBody
```

**Async**

```python
result = await async_client.launch_configuration_api.with_raw_response.create_launch_configuration(
    ActionCreateLaunchConfigurationRequest(launch_configuration_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLaunchConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateLaunchConfigurationRequest](amazon_ec2_auto_scaling/models/action_create_launch_configuration_request.py) \| [ActionCreateLaunchConfigurationRequestDict](amazon_ec2_auto_scaling/models/action_create_launch_configuration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [CreateLaunchConfigurationErrorBody](amazon_ec2_auto_scaling/errors/create_launch_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLaunchConfigurationErrorBody](amazon_ec2_auto_scaling/errors/create_launch_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_launch_configuration(body: ActionDeleteLaunchConfigurationRequest | ActionDeleteLaunchConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLaunchConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified launch configuration. The launch configuration must not be attached to an Auto Scaling group. When this call completes, the launch configuration is no longer available for use.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.launch_configuration_api.with_raw_response.delete_launch_configuration(
    ActionDeleteLaunchConfigurationRequest(launch_configuration_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLaunchConfigurationErrorBody
```

**Async**

```python
result = await async_client.launch_configuration_api.with_raw_response.delete_launch_configuration(
    ActionDeleteLaunchConfigurationRequest(launch_configuration_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLaunchConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteLaunchConfigurationRequest](amazon_ec2_auto_scaling/models/action_delete_launch_configuration_request.py) \| [ActionDeleteLaunchConfigurationRequestDict](amazon_ec2_auto_scaling/models/action_delete_launch_configuration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DeleteLaunchConfigurationErrorBody](amazon_ec2_auto_scaling/errors/delete_launch_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLaunchConfigurationErrorBody](amazon_ec2_auto_scaling/errors/delete_launch_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_launch_configurations(body: ActionDescribeLaunchConfigurationsRequest | ActionDescribeLaunchConfigurationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLaunchConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the launch configurations in the account and Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.launch_configuration_api.with_raw_response.describe_launch_configurations(
    ActionDescribeLaunchConfigurationsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLaunchConfigurationsErrorBody
```

**Async**

```python
result = await async_client.launch_configuration_api.with_raw_response.describe_launch_configurations(
    ActionDescribeLaunchConfigurationsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLaunchConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeLaunchConfigurationsRequest](amazon_ec2_auto_scaling/models/action_describe_launch_configurations_request.py) \| [ActionDescribeLaunchConfigurationsRequestDict](amazon_ec2_auto_scaling/models/action_describe_launch_configurations_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeLaunchConfigurationsErrorBody](amazon_ec2_auto_scaling/errors/describe_launch_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLaunchConfigurationsErrorBody](amazon_ec2_auto_scaling/errors/describe_launch_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LifecycleHookApi

> Source: [LifecycleHookApi](amazon_ec2_auto_scaling/apis/lifecycle_hook_api.py)

<details>
<summary><code>def delete_lifecycle_hook(body: ActionDeleteLifecycleHookRequest | ActionDeleteLifecycleHookRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLifecycleHookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified lifecycle hook. If there are any outstanding lifecycle actions, they are completed first (ABANDON for launching instances, CONTINUE for terminating instances).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_hook_api.with_raw_response.delete_lifecycle_hook(
    ActionDeleteLifecycleHookRequest(
        lifecycle_hook_name="some example string", auto_scaling_group_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLifecycleHookErrorBody
```

**Async**

```python
result = await async_client.lifecycle_hook_api.with_raw_response.delete_lifecycle_hook(
    ActionDeleteLifecycleHookRequest(
        lifecycle_hook_name="some example string", auto_scaling_group_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLifecycleHookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteLifecycleHookRequest](amazon_ec2_auto_scaling/models/action_delete_lifecycle_hook_request.py) \| [ActionDeleteLifecycleHookRequestDict](amazon_ec2_auto_scaling/models/action_delete_lifecycle_hook_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DeleteLifecycleHookErrorBody](amazon_ec2_auto_scaling/errors/delete_lifecycle_hook_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLifecycleHookErrorBody](amazon_ec2_auto_scaling/errors/delete_lifecycle_hook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_lifecycle_hooks(body: ActionDescribeLifecycleHooksRequest | ActionDescribeLifecycleHooksRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLifecycleHooksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the lifecycle hooks for the specified Auto Scaling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_hook_api.with_raw_response.describe_lifecycle_hooks(
    ActionDescribeLifecycleHooksRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLifecycleHooksErrorBody
```

**Async**

```python
result = await async_client.lifecycle_hook_api.with_raw_response.describe_lifecycle_hooks(
    ActionDescribeLifecycleHooksRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLifecycleHooksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeLifecycleHooksRequest](amazon_ec2_auto_scaling/models/action_describe_lifecycle_hooks_request.py) \| [ActionDescribeLifecycleHooksRequestDict](amazon_ec2_auto_scaling/models/action_describe_lifecycle_hooks_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeLifecycleHooksErrorBody](amazon_ec2_auto_scaling/errors/describe_lifecycle_hooks_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLifecycleHooksErrorBody](amazon_ec2_auto_scaling/errors/describe_lifecycle_hooks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_lifecycle_hook(body: ActionPutLifecycleHookRequest | ActionPutLifecycleHookRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutLifecycleHookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a lifecycle hook for the specified Auto Scaling group. Lifecycle hooks let you create solutions that are aware of events in the Auto Scaling instance lifecycle, and then perform a custom action on instances when the corresponding lifecycle event occurs. This step is a part of the procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch configuration with a user data script that runs while an instance is in a wait state due to a lifecycle hook. (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your Lambda function when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a notification target and an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2 Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook. Specify whether the hook is used when the instances launch or terminate. If you need more time, record the lifecycle action heartbeat to keep the instance in a wait state using the RecordLifecycleActionHeartbeat API call. If you finish before the timeout period

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_hook_api.with_raw_response.put_lifecycle_hook(
    ActionPutLifecycleHookRequest(
        lifecycle_hook_name="some example string", auto_scaling_group_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLifecycleHookErrorBody
```

**Async**

```python
result = await async_client.lifecycle_hook_api.with_raw_response.put_lifecycle_hook(
    ActionPutLifecycleHookRequest(
        lifecycle_hook_name="some example string", auto_scaling_group_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLifecycleHookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutLifecycleHookRequest](amazon_ec2_auto_scaling/models/action_put_lifecycle_hook_request.py) \| [ActionPutLifecycleHookRequestDict](amazon_ec2_auto_scaling/models/action_put_lifecycle_hook_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [PutLifecycleHookErrorBody](amazon_ec2_auto_scaling/errors/put_lifecycle_hook_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutLifecycleHookErrorBody](amazon_ec2_auto_scaling/errors/put_lifecycle_hook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LoadBalancer

> Source: [LoadBalancer](amazon_ec2_auto_scaling/apis/load_balancer.py)

<details>
<summary><code>def attach_load_balancers(body: ActionAttachLoadBalancersRequest | ActionAttachLoadBalancersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachLoadBalancersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API operation is superseded by AttachTrafficSources, which can attach multiple traffic sources types. We recommend using AttachTrafficSources to simplify how you manage traffic sources. However, we continue to support AttachLoadBalancers. You can use both the original AttachLoadBalancers API operation and AttachTrafficSources on the same Auto Scaling group. Attaches one or more Classic Load Balancers to the specified Auto Scaling group. Amazon EC2 Auto Scaling registers the running instances with these Classic Load Balancers. To describe the load balancers for an Auto Scaling group, call the DescribeLoadBalancers API. To detach a load balancer from the Auto Scaling group, call the DetachLoadBalancers API. This operation is additive and does not detach existing Classic Load Balancers or target groups from the Auto Scaling group. For more information, see Use Elastic Load Balancing to distribute traffic across the instances in your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancer.with_raw_response.attach_load_balancers(
    ActionAttachLoadBalancersRequest(
        auto_scaling_group_name="some example string", load_balancer_names=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachLoadBalancersErrorBody
```

**Async**

```python
result = await async_client.load_balancer.with_raw_response.attach_load_balancers(
    ActionAttachLoadBalancersRequest(
        auto_scaling_group_name="some example string", load_balancer_names=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachLoadBalancersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAttachLoadBalancersRequest](amazon_ec2_auto_scaling/models/action_attach_load_balancers_request.py) \| [ActionAttachLoadBalancersRequestDict](amazon_ec2_auto_scaling/models/action_attach_load_balancers_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [AttachLoadBalancersErrorBody](amazon_ec2_auto_scaling/errors/attach_load_balancers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachLoadBalancersErrorBody](amazon_ec2_auto_scaling/errors/attach_load_balancers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_load_balancers(body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLoadBalancersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API operation is superseded by DescribeTrafficSources, which can describe multiple traffic sources types. We recommend using DescribeTrafficSources to simplify how you manage traffic sources. However, we continue to support DescribeLoadBalancers. You can use both the original DescribeLoadBalancers API operation and DescribeTrafficSources on the same Auto Scaling group. Gets information about the load balancers for the specified Auto Scaling group. This operation describes only Classic Load Balancers. If you have Application Load Balancers, Network Load Balancers, or Gateway Load Balancers, use the DescribeLoadBalancerTargetGroups API instead. To determine the attachment status of the load balancer, use the State element in the response. When you attach a load balancer to an Auto Scaling group, the initial State value is Adding. The state transitions to Added after all Auto Scaling instances are registered with the load balancer. If Elastic Load Balancing health checks are enabled for the Auto Scaling group, the state transitions to InService after at least one Auto Scaling instance passes the health check. When the load balancer is in the InService state, Amazon EC2 Auto Scali

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancer.with_raw_response.describe_load_balancers(
    ActionDescribeLoadBalancersRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancersErrorBody
```

**Async**

```python
result = await async_client.load_balancer.with_raw_response.describe_load_balancers(
    ActionDescribeLoadBalancersRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeLoadBalancersRequest](amazon_ec2_auto_scaling/models/action_describe_load_balancers_request.py) \| [ActionDescribeLoadBalancersRequestDict](amazon_ec2_auto_scaling/models/action_describe_load_balancers_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeLoadBalancersErrorBody](amazon_ec2_auto_scaling/errors/describe_load_balancers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLoadBalancersErrorBody](amazon_ec2_auto_scaling/errors/describe_load_balancers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_load_balancers(body: ActionDetachLoadBalancersRequest | ActionDetachLoadBalancersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachLoadBalancersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API operation is superseded by DetachTrafficSources, which can detach multiple traffic sources types. We recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support DetachLoadBalancers. You can use both the original DetachLoadBalancers API operation and DetachTrafficSources on the same Auto Scaling group. Detaches one or more Classic Load Balancers from the specified Auto Scaling group. This operation detaches only Classic Load Balancers. If you have Application Load Balancers, Network Load Balancers, or Gateway Load Balancers, use the DetachLoadBalancerTargetGroups API instead. When you detach a load balancer, it enters the Removing state while deregistering the instances in the group. When all instances are deregistered, then you can no longer describe the load balancer using the DescribeLoadBalancers API call. The instances remain running.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancer.with_raw_response.detach_load_balancers(
    ActionDetachLoadBalancersRequest(
        auto_scaling_group_name="some example string", load_balancer_names=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachLoadBalancersErrorBody
```

**Async**

```python
result = await async_client.load_balancer.with_raw_response.detach_load_balancers(
    ActionDetachLoadBalancersRequest(
        auto_scaling_group_name="some example string", load_balancer_names=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachLoadBalancersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetachLoadBalancersRequest](amazon_ec2_auto_scaling/models/action_detach_load_balancers_request.py) \| [ActionDetachLoadBalancersRequestDict](amazon_ec2_auto_scaling/models/action_detach_load_balancers_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DetachLoadBalancersErrorBody](amazon_ec2_auto_scaling/errors/detach_load_balancers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachLoadBalancersErrorBody](amazon_ec2_auto_scaling/errors/detach_load_balancers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LoadBalancerTargetGroup

> Source: [LoadBalancerTargetGroup](amazon_ec2_auto_scaling/apis/load_balancer_target_group.py)

<details>
<summary><code>def attach_load_balancer_target_groups(body: ActionAttachLoadBalancerTargetGroupsRequest | ActionAttachLoadBalancerTargetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachLoadBalancerTargetGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API operation is superseded by AttachTrafficSources, which can attach multiple traffic sources types. We recommend using AttachTrafficSources to simplify how you manage traffic sources. However, we continue to support AttachLoadBalancerTargetGroups. You can use both the original AttachLoadBalancerTargetGroups API operation and AttachTrafficSources on the same Auto Scaling group. Attaches one or more target groups to the specified Auto Scaling group. This operation is used with the following load balancer types: Application Load Balancer - Operates at the application layer (layer 7) and supports HTTP and HTTPS. Network Load Balancer - Operates at the transport layer (layer 4) and supports TCP, TLS, and UDP. Gateway Load Balancer - Operates at the network layer (layer 3). To describe the target groups for an Auto Scaling group, call the DescribeLoadBalancerTargetGroups API. To detach the target group from the Auto Scaling group, call the DetachLoadBalancerTargetGroups API. This operation is additive and does not detach existing target groups or Classic Load Balancers from the Auto Scaling group. For more information, see Use Elastic Load Balancing to distribute traffic across th

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancer_target_group.with_raw_response.attach_load_balancer_target_groups(
    ActionAttachLoadBalancerTargetGroupsRequest(
        auto_scaling_group_name="some example string", target_group_arns=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachLoadBalancerTargetGroupsErrorBody
```

**Async**

```python
result = await async_client.load_balancer_target_group.with_raw_response.attach_load_balancer_target_groups(
    ActionAttachLoadBalancerTargetGroupsRequest(
        auto_scaling_group_name="some example string", target_group_arns=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachLoadBalancerTargetGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAttachLoadBalancerTargetGroupsRequest](amazon_ec2_auto_scaling/models/action_attach_load_balancer_target_groups_request.py) \| [ActionAttachLoadBalancerTargetGroupsRequestDict](amazon_ec2_auto_scaling/models/action_attach_load_balancer_target_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [AttachLoadBalancerTargetGroupsErrorBody](amazon_ec2_auto_scaling/errors/attach_load_balancer_target_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachLoadBalancerTargetGroupsErrorBody](amazon_ec2_auto_scaling/errors/attach_load_balancer_target_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_load_balancer_target_groups(body: ActionDescribeLoadBalancerTargetGroupsRequest | ActionDescribeLoadBalancerTargetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLoadBalancerTargetGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API operation is superseded by DescribeTrafficSources, which can describe multiple traffic sources types. We recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support DescribeLoadBalancerTargetGroups. You can use both the original DescribeLoadBalancerTargetGroups API operation and DescribeTrafficSources on the same Auto Scaling group. Gets information about the Elastic Load Balancing target groups for the specified Auto Scaling group. To determine the attachment status of the target group, use the State element in the response. When you attach a target group to an Auto Scaling group, the initial State value is Adding. The state transitions to Added after all Auto Scaling instances are registered with the target group. If Elastic Load Balancing health checks are enabled for the Auto Scaling group, the state transitions to InService after at least one Auto Scaling instance passes the health check. When the target group is in the InService state, Amazon EC2 Auto Scaling can terminate and replace any instances that are reported as unhealthy. If no registered instances pass the health checks, the target group doesn't enter the

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancer_target_group.with_raw_response.describe_load_balancer_target_groups(
    ActionDescribeLoadBalancerTargetGroupsRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancerTargetGroupsErrorBody
```

**Async**

```python
result = await async_client.load_balancer_target_group.with_raw_response.describe_load_balancer_target_groups(
    ActionDescribeLoadBalancerTargetGroupsRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancerTargetGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeLoadBalancerTargetGroupsRequest](amazon_ec2_auto_scaling/models/action_describe_load_balancer_target_groups_request.py) \| [ActionDescribeLoadBalancerTargetGroupsRequestDict](amazon_ec2_auto_scaling/models/action_describe_load_balancer_target_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeLoadBalancerTargetGroupsErrorBody](amazon_ec2_auto_scaling/errors/describe_load_balancer_target_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLoadBalancerTargetGroupsErrorBody](amazon_ec2_auto_scaling/errors/describe_load_balancer_target_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_load_balancer_target_groups(body: ActionDetachLoadBalancerTargetGroupsRequest | ActionDetachLoadBalancerTargetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachLoadBalancerTargetGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API operation is superseded by DetachTrafficSources, which can detach multiple traffic sources types. We recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support DetachLoadBalancerTargetGroups. You can use both the original DetachLoadBalancerTargetGroups API operation and DetachTrafficSources on the same Auto Scaling group. Detaches one or more target groups from the specified Auto Scaling group. When you detach a target group, it enters the Removing state while deregistering the instances in the group. When all instances are deregistered, then you can no longer describe the target group using the DescribeLoadBalancerTargetGroups API call. The instances remain running. You can use this operation to detach target groups that were attached by using AttachLoadBalancerTargetGroups, but not for target groups that were attached by using AttachTrafficSources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancer_target_group.with_raw_response.detach_load_balancer_target_groups(
    ActionDetachLoadBalancerTargetGroupsRequest(
        auto_scaling_group_name="some example string", target_group_arns=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachLoadBalancerTargetGroupsErrorBody
```

**Async**

```python
result = await async_client.load_balancer_target_group.with_raw_response.detach_load_balancer_target_groups(
    ActionDetachLoadBalancerTargetGroupsRequest(
        auto_scaling_group_name="some example string", target_group_arns=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachLoadBalancerTargetGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetachLoadBalancerTargetGroupsRequest](amazon_ec2_auto_scaling/models/action_detach_load_balancer_target_groups_request.py) \| [ActionDetachLoadBalancerTargetGroupsRequestDict](amazon_ec2_auto_scaling/models/action_detach_load_balancer_target_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DetachLoadBalancerTargetGroupsErrorBody](amazon_ec2_auto_scaling/errors/detach_load_balancer_target_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachLoadBalancerTargetGroupsErrorBody](amazon_ec2_auto_scaling/errors/detach_load_balancer_target_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## NotificationConfigurationApi

> Source: [NotificationConfigurationApi](amazon_ec2_auto_scaling/apis/notification_configuration_api.py)

<details>
<summary><code>def delete_notification_configuration(body: ActionDeleteNotificationConfigurationRequest | ActionDeleteNotificationConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteNotificationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified notification.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notification_configuration_api.with_raw_response.delete_notification_configuration(
    ActionDeleteNotificationConfigurationRequest(
        auto_scaling_group_name="some example string", topic_arn="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNotificationConfigurationErrorBody
```

**Async**

```python
result = await async_client.notification_configuration_api.with_raw_response.delete_notification_configuration(
    ActionDeleteNotificationConfigurationRequest(
        auto_scaling_group_name="some example string", topic_arn="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNotificationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteNotificationConfigurationRequest](amazon_ec2_auto_scaling/models/action_delete_notification_configuration_request.py) \| [ActionDeleteNotificationConfigurationRequestDict](amazon_ec2_auto_scaling/models/action_delete_notification_configuration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DeleteNotificationConfigurationErrorBody](amazon_ec2_auto_scaling/errors/delete_notification_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteNotificationConfigurationErrorBody](amazon_ec2_auto_scaling/errors/delete_notification_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_notification_configurations(body: ActionDescribeNotificationConfigurationsRequest | ActionDescribeNotificationConfigurationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeNotificationConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the Amazon SNS notifications that are configured for one or more Auto Scaling groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notification_configuration_api.with_raw_response.describe_notification_configurations(
    ActionDescribeNotificationConfigurationsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeNotificationConfigurationsErrorBody
```

**Async**

```python
result = await async_client.notification_configuration_api.with_raw_response.describe_notification_configurations(
    ActionDescribeNotificationConfigurationsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeNotificationConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeNotificationConfigurationsRequest](amazon_ec2_auto_scaling/models/action_describe_notification_configurations_request.py) \| [ActionDescribeNotificationConfigurationsRequestDict](amazon_ec2_auto_scaling/models/action_describe_notification_configurations_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeNotificationConfigurationsErrorBody](amazon_ec2_auto_scaling/errors/describe_notification_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeNotificationConfigurationsErrorBody](amazon_ec2_auto_scaling/errors/describe_notification_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_notification_configuration(body: ActionPutNotificationConfigurationRequest | ActionPutNotificationConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutNotificationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures an Auto Scaling group to send notifications when specified events take place. Subscribers to the specified topic can have messages delivered to an endpoint such as a web server or an email address. This configuration overwrites any existing configuration. For more information, see Amazon SNS notification options for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. If you exceed your maximum limit of SNS topics, which is 10 per Auto Scaling group, the call fails.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notification_configuration_api.with_raw_response.put_notification_configuration(
    ActionPutNotificationConfigurationRequest(
        auto_scaling_group_name="some example string",
        topic_arn="some example string",
        notification_types=["some example string"],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutNotificationConfigurationErrorBody
```

**Async**

```python
result = await async_client.notification_configuration_api.with_raw_response.put_notification_configuration(
    ActionPutNotificationConfigurationRequest(
        auto_scaling_group_name="some example string",
        topic_arn="some example string",
        notification_types=["some example string"],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutNotificationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutNotificationConfigurationRequest](amazon_ec2_auto_scaling/models/action_put_notification_configuration_request.py) \| [ActionPutNotificationConfigurationRequestDict](amazon_ec2_auto_scaling/models/action_put_notification_configuration_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [PutNotificationConfigurationErrorBody](amazon_ec2_auto_scaling/errors/put_notification_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutNotificationConfigurationErrorBody](amazon_ec2_auto_scaling/errors/put_notification_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_ec2_auto_scaling/apis/operations.py)

<details>
<summary><code>def attach_instances(body: ActionAttachInstancesRequest | ActionAttachInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches one or more EC2 instances to the specified Auto Scaling group. When you attach instances, Amazon EC2 Auto Scaling increases the desired capacity of the group by the number of instances being attached. If the number of instances being attached plus the desired capacity of the group exceeds the maximum size of the group, the operation fails. If there is a Classic Load Balancer attached to your Auto Scaling group, the instances are also registered with the load balancer. If there are target groups attached to your Auto Scaling group, the instances are also registered with the target groups. For more information, see Detach or attach instances in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.attach_instances(
    ActionAttachInstancesRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachInstancesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.attach_instances(
    ActionAttachInstancesRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAttachInstancesRequest](amazon_ec2_auto_scaling/models/action_attach_instances_request.py) \| [ActionAttachInstancesRequestDict](amazon_ec2_auto_scaling/models/action_attach_instances_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [AttachInstancesErrorBody](amazon_ec2_auto_scaling/errors/attach_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachInstancesErrorBody](amazon_ec2_auto_scaling/errors/attach_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_put_scheduled_update_group_action(body: ActionBatchPutScheduledUpdateGroupActionRequest | ActionBatchPutScheduledUpdateGroupActionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchPutScheduledUpdateGroupActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates one or more scheduled scaling actions for an Auto Scaling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_put_scheduled_update_group_action(
    ActionBatchPutScheduledUpdateGroupActionRequest(
        auto_scaling_group_name="some example string",
        scheduled_update_group_actions=[ScheduledUpdateGroupActionRequest(scheduled_action_name="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchPutScheduledUpdateGroupActionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_put_scheduled_update_group_action(
    ActionBatchPutScheduledUpdateGroupActionRequest(
        auto_scaling_group_name="some example string",
        scheduled_update_group_actions=[ScheduledUpdateGroupActionRequest(scheduled_action_name="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchPutScheduledUpdateGroupActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionBatchPutScheduledUpdateGroupActionRequest](amazon_ec2_auto_scaling/models/action_batch_put_scheduled_update_group_action_request.py) \| [ActionBatchPutScheduledUpdateGroupActionRequestDict](amazon_ec2_auto_scaling/models/action_batch_put_scheduled_update_group_action_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [BatchPutScheduledUpdateGroupActionErrorBody](amazon_ec2_auto_scaling/errors/batch_put_scheduled_update_group_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchPutScheduledUpdateGroupActionErrorBody](amazon_ec2_auto_scaling/errors/batch_put_scheduled_update_group_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_instance_refresh(body: ActionCancelInstanceRefreshRequest | ActionCancelInstanceRefreshRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelInstanceRefreshErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels an instance refresh or rollback that is in progress. If an instance refresh or rollback is not in progress, an ActiveInstanceRefreshNotFound error occurs. This operation is part of the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group after you make configuration changes. When you cancel an instance refresh, this does not roll back any changes that it made. Use the RollbackInstanceRefresh API to roll back instead.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.cancel_instance_refresh(
    ActionCancelInstanceRefreshRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelInstanceRefreshErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.cancel_instance_refresh(
    ActionCancelInstanceRefreshRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelInstanceRefreshErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCancelInstanceRefreshRequest](amazon_ec2_auto_scaling/models/action_cancel_instance_refresh_request.py) \| [ActionCancelInstanceRefreshRequestDict](amazon_ec2_auto_scaling/models/action_cancel_instance_refresh_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [CancelInstanceRefreshErrorBody](amazon_ec2_auto_scaling/errors/cancel_instance_refresh_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelInstanceRefreshErrorBody](amazon_ec2_auto_scaling/errors/cancel_instance_refresh_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def complete_lifecycle_action(body: ActionCompleteLifecycleActionRequest | ActionCompleteLifecycleActionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CompleteLifecycleActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Completes the lifecycle action for the specified token or instance with the specified result. This step is a part of the procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch configuration with a user data script that runs while an instance is in a wait state due to a lifecycle hook. (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your Lambda function when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a notification target and an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2 Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook. Specify whether the hook is used when the instances launch or terminate. If you need more time, record the lifecycle action heartbeat to keep the instance in a wait state. If you finish before the timeout period ends, send a callback by using the CompleteLifecycleAction API call. For more information, see Complete a lifecycle action in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.complete_lifecycle_action(
    ActionCompleteLifecycleActionRequest(
        lifecycle_hook_name="some example string",
        auto_scaling_group_name="some example string",
        lifecycle_action_result="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompleteLifecycleActionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.complete_lifecycle_action(
    ActionCompleteLifecycleActionRequest(
        lifecycle_hook_name="some example string",
        auto_scaling_group_name="some example string",
        lifecycle_action_result="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompleteLifecycleActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCompleteLifecycleActionRequest](amazon_ec2_auto_scaling/models/action_complete_lifecycle_action_request.py) \| [ActionCompleteLifecycleActionRequestDict](amazon_ec2_auto_scaling/models/action_complete_lifecycle_action_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [CompleteLifecycleActionErrorBody](amazon_ec2_auto_scaling/errors/complete_lifecycle_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CompleteLifecycleActionErrorBody](amazon_ec2_auto_scaling/errors/complete_lifecycle_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_or_update_tags(body: ActionCreateOrUpdateTagsRequest | ActionCreateOrUpdateTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateOrUpdateTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates tags for the specified Auto Scaling group. When you specify a tag with a key that already exists, the operation overwrites the previous tag definition, and you do not get an error message. For more information, see Tag Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_or_update_tags(
    ActionCreateOrUpdateTagsRequest(tags=[TagModel(key="some example string")])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOrUpdateTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_or_update_tags(
    ActionCreateOrUpdateTagsRequest(tags=[TagModel(key="some example string")])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOrUpdateTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateOrUpdateTagsRequest](amazon_ec2_auto_scaling/models/action_create_or_update_tags_request.py) \| [ActionCreateOrUpdateTagsRequestDict](amazon_ec2_auto_scaling/models/action_create_or_update_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [CreateOrUpdateTagsErrorBody](amazon_ec2_auto_scaling/errors/create_or_update_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateOrUpdateTagsErrorBody](amazon_ec2_auto_scaling/errors/create_or_update_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_tags(body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified tags.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_tags(
    ActionDeleteTagsRequest(tags=[TagModel(key="some example string")])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_tags(
    ActionDeleteTagsRequest(tags=[TagModel(key="some example string")])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteTagsRequest](amazon_ec2_auto_scaling/models/action_delete_tags_request.py) \| [ActionDeleteTagsRequestDict](amazon_ec2_auto_scaling/models/action_delete_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DeleteTagsErrorBody](amazon_ec2_auto_scaling/errors/delete_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTagsErrorBody](amazon_ec2_auto_scaling/errors/delete_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_account_limits(body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAccountLimitsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the current Amazon EC2 Auto Scaling resource quotas for your account. When you establish an Amazon Web Services account, the account has initial quotas on the maximum number of Auto Scaling groups and launch configurations that you can create in a given Region. For more information, see Quotas for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_account_limits(ActionDescribeAccountLimitsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccountLimitsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_account_limits(ActionDescribeAccountLimitsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccountLimitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeAccountLimitsRequest](amazon_ec2_auto_scaling/models/action_describe_account_limits_request.py) \| [ActionDescribeAccountLimitsRequestDict](amazon_ec2_auto_scaling/models/action_describe_account_limits_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeAccountLimitsErrorBody](amazon_ec2_auto_scaling/errors/describe_account_limits_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAccountLimitsErrorBody](amazon_ec2_auto_scaling/errors/describe_account_limits_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_account_settings(body: ActionDescribeAccountSettingsRequest | ActionDescribeAccountSettingsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAccountSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the current Amazon EC2 Auto Scaling account settings for your account. Account settings are a framework that allows you to enable or disable features for your account. The framework also gives you visibility into features that will be enforced by a given date, providing a time window to prepare for backwards-incompatible changes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_account_settings(ActionDescribeAccountSettingsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccountSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_account_settings(
    ActionDescribeAccountSettingsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccountSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeAccountSettingsRequest](amazon_ec2_auto_scaling/models/action_describe_account_settings_request.py) \| [ActionDescribeAccountSettingsRequestDict](amazon_ec2_auto_scaling/models/action_describe_account_settings_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeAccountSettingsErrorBody](amazon_ec2_auto_scaling/errors/describe_account_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAccountSettingsErrorBody](amazon_ec2_auto_scaling/errors/describe_account_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_adjustment_types(body: ActionDescribeAdjustmentTypesRequest | ActionDescribeAdjustmentTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAdjustmentTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the available adjustment types for step scaling and simple scaling policies. The following adjustment types are supported: ChangeInCapacity ExactCapacity PercentChangeInCapacity

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_adjustment_types(ActionDescribeAdjustmentTypesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAdjustmentTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_adjustment_types(
    ActionDescribeAdjustmentTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAdjustmentTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeAdjustmentTypesRequest](amazon_ec2_auto_scaling/models/action_describe_adjustment_types_request.py) \| [ActionDescribeAdjustmentTypesRequestDict](amazon_ec2_auto_scaling/models/action_describe_adjustment_types_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeAdjustmentTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_adjustment_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAdjustmentTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_adjustment_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_auto_scaling_instances(body: ActionDescribeAutoScalingInstancesRequest | ActionDescribeAutoScalingInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAutoScalingInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the Auto Scaling instances in the account and Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_auto_scaling_instances(
    ActionDescribeAutoScalingInstancesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAutoScalingInstancesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_auto_scaling_instances(
    ActionDescribeAutoScalingInstancesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAutoScalingInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeAutoScalingInstancesRequest](amazon_ec2_auto_scaling/models/action_describe_auto_scaling_instances_request.py) \| [ActionDescribeAutoScalingInstancesRequestDict](amazon_ec2_auto_scaling/models/action_describe_auto_scaling_instances_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeAutoScalingInstancesErrorBody](amazon_ec2_auto_scaling/errors/describe_auto_scaling_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAutoScalingInstancesErrorBody](amazon_ec2_auto_scaling/errors/describe_auto_scaling_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_auto_scaling_notification_types(body: ActionDescribeAutoScalingNotificationTypesRequest | ActionDescribeAutoScalingNotificationTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAutoScalingNotificationTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the notification types that are supported by Amazon EC2 Auto Scaling.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_auto_scaling_notification_types(
    ActionDescribeAutoScalingNotificationTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAutoScalingNotificationTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_auto_scaling_notification_types(
    ActionDescribeAutoScalingNotificationTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAutoScalingNotificationTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeAutoScalingNotificationTypesRequest](amazon_ec2_auto_scaling/models/action_describe_auto_scaling_notification_types_request.py) \| [ActionDescribeAutoScalingNotificationTypesRequestDict](amazon_ec2_auto_scaling/models/action_describe_auto_scaling_notification_types_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeAutoScalingNotificationTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_auto_scaling_notification_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAutoScalingNotificationTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_auto_scaling_notification_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_instance_refreshes(body: ActionDescribeInstanceRefreshesRequest | ActionDescribeInstanceRefreshesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeInstanceRefreshesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the instance refreshes for the specified Auto Scaling group from the previous six weeks. This operation is part of the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group after you make configuration changes. To help you determine the status of an instance refresh, Amazon EC2 Auto Scaling returns information about the instance refreshes you previously initiated, including their status, start time, end time, the percentage of the instance refresh that is complete, and the number of instances remaining to update before the instance refresh is complete. If a rollback is initiated while an instance refresh is in progress, Amazon EC2 Auto Scaling also returns information about the rollback of the instance refresh.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_instance_refreshes(
    ActionDescribeInstanceRefreshesRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInstanceRefreshesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_instance_refreshes(
    ActionDescribeInstanceRefreshesRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInstanceRefreshesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeInstanceRefreshesRequest](amazon_ec2_auto_scaling/models/action_describe_instance_refreshes_request.py) \| [ActionDescribeInstanceRefreshesRequestDict](amazon_ec2_auto_scaling/models/action_describe_instance_refreshes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeInstanceRefreshesErrorBody](amazon_ec2_auto_scaling/errors/describe_instance_refreshes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeInstanceRefreshesErrorBody](amazon_ec2_auto_scaling/errors/describe_instance_refreshes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_lifecycle_hook_types(body: ActionDescribeLifecycleHookTypesRequest | ActionDescribeLifecycleHookTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLifecycleHookTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the available types of lifecycle hooks. The following hook types are supported: autoscaling:EC2_INSTANCE_LAUNCHING autoscaling:EC2_INSTANCE_TERMINATING

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_lifecycle_hook_types(ActionDescribeLifecycleHookTypesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLifecycleHookTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_lifecycle_hook_types(
    ActionDescribeLifecycleHookTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLifecycleHookTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeLifecycleHookTypesRequest](amazon_ec2_auto_scaling/models/action_describe_lifecycle_hook_types_request.py) \| [ActionDescribeLifecycleHookTypesRequestDict](amazon_ec2_auto_scaling/models/action_describe_lifecycle_hook_types_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeLifecycleHookTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_lifecycle_hook_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLifecycleHookTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_lifecycle_hook_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_metric_collection_types(body: ActionDescribeMetricCollectionTypesRequest | ActionDescribeMetricCollectionTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMetricCollectionTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the available CloudWatch metrics for Amazon EC2 Auto Scaling.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_metric_collection_types(
    ActionDescribeMetricCollectionTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetricCollectionTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_metric_collection_types(
    ActionDescribeMetricCollectionTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMetricCollectionTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeMetricCollectionTypesRequest](amazon_ec2_auto_scaling/models/action_describe_metric_collection_types_request.py) \| [ActionDescribeMetricCollectionTypesRequestDict](amazon_ec2_auto_scaling/models/action_describe_metric_collection_types_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeMetricCollectionTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_metric_collection_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMetricCollectionTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_metric_collection_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_scaling_activities(body: ActionDescribeScalingActivitiesRequest | ActionDescribeScalingActivitiesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeScalingActivitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the scaling activities in the account and Region. When scaling events occur, you see a record of the scaling activity in the scaling activities. For more information, see Verify a scaling activity for an Auto Scaling group in the Amazon EC2 Auto Scaling User Guide. If the scaling event succeeds, the value of the StatusCode element in the response is Successful. If an attempt to launch instances failed, the StatusCode value is Failed or Cancelled and the StatusMessage element in the response indicates the cause of the failure. For help interpreting the StatusMessage, see Troubleshooting Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_scaling_activities(ActionDescribeScalingActivitiesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingActivitiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_scaling_activities(
    ActionDescribeScalingActivitiesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingActivitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeScalingActivitiesRequest](amazon_ec2_auto_scaling/models/action_describe_scaling_activities_request.py) \| [ActionDescribeScalingActivitiesRequestDict](amazon_ec2_auto_scaling/models/action_describe_scaling_activities_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeScalingActivitiesErrorBody](amazon_ec2_auto_scaling/errors/describe_scaling_activities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeScalingActivitiesErrorBody](amazon_ec2_auto_scaling/errors/describe_scaling_activities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_scaling_plan_resources(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeScalingPlanResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the scalable resources in the specified scaling plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_scaling_plan_resources(
    XAmzTarget.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_DESCRIBE_SCALING_PLAN_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingPlanResourcesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_scaling_plan_resources(
    XAmzTarget.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_DESCRIBE_SCALING_PLAN_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingPlanResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_ec2_auto_scaling/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeScalingPlanResourcesErrorBody](amazon_ec2_auto_scaling/errors/describe_scaling_plan_resources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeScalingPlanResourcesErrorBody](amazon_ec2_auto_scaling/errors/describe_scaling_plan_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_scaling_process_types(body: ActionDescribeScalingProcessTypesRequest | ActionDescribeScalingProcessTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeScalingProcessTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the scaling process types for use with the ResumeProcesses and SuspendProcesses APIs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_scaling_process_types(ActionDescribeScalingProcessTypesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingProcessTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_scaling_process_types(
    ActionDescribeScalingProcessTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingProcessTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeScalingProcessTypesRequest](amazon_ec2_auto_scaling/models/action_describe_scaling_process_types_request.py) \| [ActionDescribeScalingProcessTypesRequestDict](amazon_ec2_auto_scaling/models/action_describe_scaling_process_types_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeScalingProcessTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_scaling_process_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeScalingProcessTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_scaling_process_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_tags(body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified tags. You can use filters to limit the results. For example, you can query for the tags for a specific Auto Scaling group. You can specify multiple values for a filter. A tag must match at least one of the specified values for it to be included in the results. You can also specify multiple filters. The result includes information for a particular tag only if it matches all the filters. If there's no match, no special message is returned. For more information, see Tag Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_tags(ActionDescribeTagsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_tags(ActionDescribeTagsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTagsRequest](amazon_ec2_auto_scaling/models/action_describe_tags_request.py) \| [ActionDescribeTagsRequestDict](amazon_ec2_auto_scaling/models/action_describe_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeTagsErrorBody](amazon_ec2_auto_scaling/errors/describe_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTagsErrorBody](amazon_ec2_auto_scaling/errors/describe_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_termination_policy_types(body: ActionDescribeTerminationPolicyTypesRequest | ActionDescribeTerminationPolicyTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTerminationPolicyTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the termination policies supported by Amazon EC2 Auto Scaling. For more information, see Configure termination policies for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_termination_policy_types(
    ActionDescribeTerminationPolicyTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTerminationPolicyTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_termination_policy_types(
    ActionDescribeTerminationPolicyTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTerminationPolicyTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTerminationPolicyTypesRequest](amazon_ec2_auto_scaling/models/action_describe_termination_policy_types_request.py) \| [ActionDescribeTerminationPolicyTypesRequestDict](amazon_ec2_auto_scaling/models/action_describe_termination_policy_types_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeTerminationPolicyTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_termination_policy_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTerminationPolicyTypesErrorBody](amazon_ec2_auto_scaling/errors/describe_termination_policy_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_instances(body: ActionDetachInstancesRequest | ActionDetachInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more instances from the specified Auto Scaling group. After the instances are detached, you can manage them independent of the Auto Scaling group. If you do not specify the option to decrement the desired capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are detached. If there is a Classic Load Balancer attached to the Auto Scaling group, the instances are deregistered from the load balancer. If there are target groups attached to the Auto Scaling group, the instances are deregistered from the target groups. For more information, see Detach or attach instances in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detach_instances(
    ActionDetachInstancesRequest(auto_scaling_group_name="some example string", should_decrement_desired_capacity=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachInstancesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detach_instances(
    ActionDetachInstancesRequest(auto_scaling_group_name="some example string", should_decrement_desired_capacity=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetachInstancesRequest](amazon_ec2_auto_scaling/models/action_detach_instances_request.py) \| [ActionDetachInstancesRequestDict](amazon_ec2_auto_scaling/models/action_detach_instances_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DetachInstancesErrorBody](amazon_ec2_auto_scaling/errors/detach_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachInstancesErrorBody](amazon_ec2_auto_scaling/errors/detach_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_metrics_collection(body: ActionDisableMetricsCollectionRequest | ActionDisableMetricsCollectionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableMetricsCollectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables group metrics collection for the specified Auto Scaling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disable_metrics_collection(
    ActionDisableMetricsCollectionRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableMetricsCollectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disable_metrics_collection(
    ActionDisableMetricsCollectionRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableMetricsCollectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDisableMetricsCollectionRequest](amazon_ec2_auto_scaling/models/action_disable_metrics_collection_request.py) \| [ActionDisableMetricsCollectionRequestDict](amazon_ec2_auto_scaling/models/action_disable_metrics_collection_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DisableMetricsCollectionErrorBody](amazon_ec2_auto_scaling/errors/disable_metrics_collection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableMetricsCollectionErrorBody](amazon_ec2_auto_scaling/errors/disable_metrics_collection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_metrics_collection(body: ActionEnableMetricsCollectionRequest | ActionEnableMetricsCollectionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableMetricsCollectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables group metrics collection for the specified Auto Scaling group. You can use these metrics to track changes in an Auto Scaling group and to set alarms on threshold values. You can view group metrics using the Amazon EC2 Auto Scaling console or the CloudWatch console. For more information, see Monitor CloudWatch metrics for your Auto Scaling groups and instances in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.enable_metrics_collection(
    ActionEnableMetricsCollectionRequest(
        auto_scaling_group_name="some example string", granularity="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableMetricsCollectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.enable_metrics_collection(
    ActionEnableMetricsCollectionRequest(
        auto_scaling_group_name="some example string", granularity="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableMetricsCollectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionEnableMetricsCollectionRequest](amazon_ec2_auto_scaling/models/action_enable_metrics_collection_request.py) \| [ActionEnableMetricsCollectionRequestDict](amazon_ec2_auto_scaling/models/action_enable_metrics_collection_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [EnableMetricsCollectionErrorBody](amazon_ec2_auto_scaling/errors/enable_metrics_collection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableMetricsCollectionErrorBody](amazon_ec2_auto_scaling/errors/enable_metrics_collection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enter_standby(body: ActionEnterStandbyRequest | ActionEnterStandbyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnterStandbyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Moves the specified instances into the standby state. If you choose to decrement the desired capacity of the Auto Scaling group, the instances can enter standby as long as the desired capacity of the Auto Scaling group after the instances are placed into standby is equal to or greater than the minimum capacity of the group. If you choose not to decrement the desired capacity of the Auto Scaling group, the Auto Scaling group launches new instances to replace the instances on standby. For more information, see Temporarily removing instances from your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.enter_standby(
    ActionEnterStandbyRequest(auto_scaling_group_name="some example string", should_decrement_desired_capacity=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnterStandbyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.enter_standby(
    ActionEnterStandbyRequest(auto_scaling_group_name="some example string", should_decrement_desired_capacity=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnterStandbyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionEnterStandbyRequest](amazon_ec2_auto_scaling/models/action_enter_standby_request.py) \| [ActionEnterStandbyRequestDict](amazon_ec2_auto_scaling/models/action_enter_standby_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [EnterStandbyErrorBody](amazon_ec2_auto_scaling/errors/enter_standby_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnterStandbyErrorBody](amazon_ec2_auto_scaling/errors/enter_standby_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def exit_standby(body: ActionExitStandbyRequest | ActionExitStandbyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExitStandbyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Moves the specified instances out of the standby state. After you put the instances back in service, the desired capacity is incremented. For more information, see Temporarily removing instances from your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.exit_standby(
    ActionExitStandbyRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExitStandbyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.exit_standby(
    ActionExitStandbyRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExitStandbyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionExitStandbyRequest](amazon_ec2_auto_scaling/models/action_exit_standby_request.py) \| [ActionExitStandbyRequestDict](amazon_ec2_auto_scaling/models/action_exit_standby_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [ExitStandbyErrorBody](amazon_ec2_auto_scaling/errors/exit_standby_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExitStandbyErrorBody](amazon_ec2_auto_scaling/errors/exit_standby_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_predictive_scaling_forecast(body: ActionGetPredictiveScalingForecastRequest | ActionGetPredictiveScalingForecastRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPredictiveScalingForecastErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the forecast data for a predictive scaling policy. Load forecasts are predictions of the hourly load values using historical load data from CloudWatch and an analysis of historical trends. Capacity forecasts are represented as predicted values for the minimum capacity that is needed on an hourly basis, based on the hourly load forecast. A minimum of 24 hours of data is required to create the initial forecasts. However, having a full 14 days of historical data results in more accurate forecasts. For more information, see Predictive scaling for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_predictive_scaling_forecast(
    ActionGetPredictiveScalingForecastRequest(
        auto_scaling_group_name="some example string",
        policy_name="some example string",
        start_time=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
        end_time=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPredictiveScalingForecastErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_predictive_scaling_forecast(
    ActionGetPredictiveScalingForecastRequest(
        auto_scaling_group_name="some example string",
        policy_name="some example string",
        start_time=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
        end_time=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPredictiveScalingForecastErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetPredictiveScalingForecastRequest](amazon_ec2_auto_scaling/models/action_get_predictive_scaling_forecast_request.py) \| [ActionGetPredictiveScalingForecastRequestDict](amazon_ec2_auto_scaling/models/action_get_predictive_scaling_forecast_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [GetPredictiveScalingForecastErrorBody](amazon_ec2_auto_scaling/errors/get_predictive_scaling_forecast_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPredictiveScalingForecastErrorBody](amazon_ec2_auto_scaling/errors/get_predictive_scaling_forecast_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_scaling_plan_resource_forecast_data(x_amz_target: XAmzTargetGetScalingPlanResourceForecastDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetScalingPlanResourceForecastDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the forecast data for a scalable resource. Capacity forecasts are represented as predicted values, or data points, that are calculated using historical data points from a specified CloudWatch load metric. Data points are available for up to 56 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_scaling_plan_resource_forecast_data(
    XAmzTargetGetScalingPlanResourceForecastData.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_GET_SCALING_PLAN_RESOURCE_FORECAST_DATA,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScalingPlanResourceForecastDataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_scaling_plan_resource_forecast_data(
    XAmzTargetGetScalingPlanResourceForecastData.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_GET_SCALING_PLAN_RESOURCE_FORECAST_DATA,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScalingPlanResourceForecastDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetScalingPlanResourceForecastDataOrStr](amazon_ec2_auto_scaling/models/enums/x_amz_target_get_scaling_plan_resource_forecast_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [GetScalingPlanResourceForecastDataErrorBody](amazon_ec2_auto_scaling/errors/get_scaling_plan_resource_forecast_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetScalingPlanResourceForecastDataErrorBody](amazon_ec2_auto_scaling/errors/get_scaling_plan_resource_forecast_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def launch_instances(body: ActionLaunchInstancesRequest | ActionLaunchInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, LaunchInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Launches a specified number of instances in an Auto Scaling group. Returns instance IDs and other details if launch is successful or error details if launch is unsuccessful.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.launch_instances(
    ActionLaunchInstancesRequest(
        auto_scaling_group_name="some example string", requested_capacity=1, client_token="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LaunchInstancesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.launch_instances(
    ActionLaunchInstancesRequest(
        auto_scaling_group_name="some example string", requested_capacity=1, client_token="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LaunchInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionLaunchInstancesRequest](amazon_ec2_auto_scaling/models/action_launch_instances_request.py) \| [ActionLaunchInstancesRequestDict](amazon_ec2_auto_scaling/models/action_launch_instances_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [LaunchInstancesErrorBody](amazon_ec2_auto_scaling/errors/launch_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[LaunchInstancesErrorBody](amazon_ec2_auto_scaling/errors/launch_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_account_setting(body: ActionPutAccountSettingRequest | ActionPutAccountSettingRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an account setting for your account. You can use this operation to opt in or opt out of features provided through account settings when permitted. Account settings give you control over features that might have backwards-incompatible changes. When Amazon EC2 Auto Scaling introduces such changes, account settings allow you to test and adopt new features. Some account settings are enforced after a specified date. This means that after the enforcement date, you can no longer modify the setting.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_account_setting(
    ActionPutAccountSettingRequest(name="some example string", value="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_account_setting(
    ActionPutAccountSettingRequest(name="some example string", value="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutAccountSettingRequest](amazon_ec2_auto_scaling/models/action_put_account_setting_request.py) \| [ActionPutAccountSettingRequestDict](amazon_ec2_auto_scaling/models/action_put_account_setting_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [RawError](amazon_ec2_auto_scaling/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_scaling_policy(body: ActionPutScalingPolicyRequest | ActionPutScalingPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutScalingPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a scaling policy for an Auto Scaling group. Scaling policies are used to scale an Auto Scaling group based on configurable metrics. If no policies are defined, the dynamic scaling and predictive scaling features are not used. For more information about using dynamic scaling, see Target tracking scaling policies and Step and simple scaling policies in the Amazon EC2 Auto Scaling User Guide. For more information about using predictive scaling, see Predictive scaling for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. You can view the scaling policies for an Auto Scaling group using the DescribePolicies API call. If you are no longer using a scaling policy, you can delete it by calling the DeletePolicy API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_scaling_policy(
    ActionPutScalingPolicyRequest(auto_scaling_group_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutScalingPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_scaling_policy(
    ActionPutScalingPolicyRequest(auto_scaling_group_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutScalingPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutScalingPolicyRequest](amazon_ec2_auto_scaling/models/action_put_scaling_policy_request.py) \| [ActionPutScalingPolicyRequestDict](amazon_ec2_auto_scaling/models/action_put_scaling_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [PutScalingPolicyErrorBody](amazon_ec2_auto_scaling/errors/put_scaling_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutScalingPolicyErrorBody](amazon_ec2_auto_scaling/errors/put_scaling_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_scheduled_update_group_action(body: ActionPutScheduledUpdateGroupActionRequest | ActionPutScheduledUpdateGroupActionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutScheduledUpdateGroupActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a scheduled scaling action for an Auto Scaling group. For more information, see Scheduled scaling in the Amazon EC2 Auto Scaling User Guide. You can view the scheduled actions for an Auto Scaling group using the DescribeScheduledActions API call. If you are no longer using a scheduled action, you can delete it by calling the DeleteScheduledAction API. If you try to schedule your action in the past, Amazon EC2 Auto Scaling returns an error message.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_scheduled_update_group_action(
    ActionPutScheduledUpdateGroupActionRequest(
        auto_scaling_group_name="some example string", scheduled_action_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutScheduledUpdateGroupActionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_scheduled_update_group_action(
    ActionPutScheduledUpdateGroupActionRequest(
        auto_scaling_group_name="some example string", scheduled_action_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutScheduledUpdateGroupActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutScheduledUpdateGroupActionRequest](amazon_ec2_auto_scaling/models/action_put_scheduled_update_group_action_request.py) \| [ActionPutScheduledUpdateGroupActionRequestDict](amazon_ec2_auto_scaling/models/action_put_scheduled_update_group_action_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [PutScheduledUpdateGroupActionErrorBody](amazon_ec2_auto_scaling/errors/put_scheduled_update_group_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutScheduledUpdateGroupActionErrorBody](amazon_ec2_auto_scaling/errors/put_scheduled_update_group_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def record_lifecycle_action_heartbeat(body: ActionRecordLifecycleActionHeartbeatRequest | ActionRecordLifecycleActionHeartbeatRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RecordLifecycleActionHeartbeatErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Records a heartbeat for the lifecycle action associated with the specified token or instance. This extends the timeout by the length of time defined using the PutLifecycleHook API call. This step is a part of the procedure for adding a lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch configuration with a user data script that runs while an instance is in a wait state due to a lifecycle hook. (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your Lambda function when an instance is put into a wait state due to a lifecycle hook. (Optional) Create a notification target and an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2 Auto Scaling to publish lifecycle notifications to the target. Create the lifecycle hook. Specify whether the hook is used when the instances launch or terminate. If you need more time, record the lifecycle action heartbeat to keep the instance in a wait state. If you finish before the timeout period ends, send a callback by using the CompleteLifecycleAction API call. For more information, see Amazon EC2 Auto Scaling lifecycle hooks i

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.record_lifecycle_action_heartbeat(
    ActionRecordLifecycleActionHeartbeatRequest(
        lifecycle_hook_name="some example string", auto_scaling_group_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RecordLifecycleActionHeartbeatErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.record_lifecycle_action_heartbeat(
    ActionRecordLifecycleActionHeartbeatRequest(
        lifecycle_hook_name="some example string", auto_scaling_group_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RecordLifecycleActionHeartbeatErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRecordLifecycleActionHeartbeatRequest](amazon_ec2_auto_scaling/models/action_record_lifecycle_action_heartbeat_request.py) \| [ActionRecordLifecycleActionHeartbeatRequestDict](amazon_ec2_auto_scaling/models/action_record_lifecycle_action_heartbeat_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [RecordLifecycleActionHeartbeatErrorBody](amazon_ec2_auto_scaling/errors/record_lifecycle_action_heartbeat_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RecordLifecycleActionHeartbeatErrorBody](amazon_ec2_auto_scaling/errors/record_lifecycle_action_heartbeat_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resume_processes(body: ActionResumeProcessesRequest | ActionResumeProcessesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResumeProcessesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resumes the specified suspended auto scaling processes, or all suspended process, for the specified Auto Scaling group. For more information, see Suspend and resume Amazon EC2 Auto Scaling processes in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.resume_processes(
    ActionResumeProcessesRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeProcessesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.resume_processes(
    ActionResumeProcessesRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeProcessesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionResumeProcessesRequest](amazon_ec2_auto_scaling/models/action_resume_processes_request.py) \| [ActionResumeProcessesRequestDict](amazon_ec2_auto_scaling/models/action_resume_processes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [ResumeProcessesErrorBody](amazon_ec2_auto_scaling/errors/resume_processes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResumeProcessesErrorBody](amazon_ec2_auto_scaling/errors/resume_processes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rollback_instance_refresh(body: ActionRollbackInstanceRefreshRequest | ActionRollbackInstanceRefreshRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RollbackInstanceRefreshErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels an instance refresh that is in progress and rolls back any changes that it made. Amazon EC2 Auto Scaling replaces any instances that were replaced during the instance refresh. This restores your Auto Scaling group to the configuration that it was using before the start of the instance refresh. This operation is part of the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group after you make configuration changes. A rollback is not supported in the following situations: There is no desired configuration specified for the instance refresh. The Auto Scaling group has a launch template that uses an Amazon Web Services Systems Manager parameter instead of an AMI ID for the ImageId property. The Auto Scaling group uses the launch template's $Latest or $Default version. When you receive a successful response from this operation, Amazon EC2 Auto Scaling immediately begins replacing instances. You can check the status of this operation through the DescribeInstanceRefreshes API operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.rollback_instance_refresh(
    ActionRollbackInstanceRefreshRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RollbackInstanceRefreshErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.rollback_instance_refresh(
    ActionRollbackInstanceRefreshRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RollbackInstanceRefreshErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRollbackInstanceRefreshRequest](amazon_ec2_auto_scaling/models/action_rollback_instance_refresh_request.py) \| [ActionRollbackInstanceRefreshRequestDict](amazon_ec2_auto_scaling/models/action_rollback_instance_refresh_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [RollbackInstanceRefreshErrorBody](amazon_ec2_auto_scaling/errors/rollback_instance_refresh_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RollbackInstanceRefreshErrorBody](amazon_ec2_auto_scaling/errors/rollback_instance_refresh_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_desired_capacity(body: ActionSetDesiredCapacityRequest | ActionSetDesiredCapacityRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetDesiredCapacityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the size of the specified Auto Scaling group. If a scale-in activity occurs as a result of a new DesiredCapacity value that is lower than the current size of the group, the Auto Scaling group uses its termination policy to determine which instances to terminate. For more information, see Manual scaling in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_desired_capacity(
    ActionSetDesiredCapacityRequest(auto_scaling_group_name="some example string", desired_capacity=1)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetDesiredCapacityErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_desired_capacity(
    ActionSetDesiredCapacityRequest(auto_scaling_group_name="some example string", desired_capacity=1)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetDesiredCapacityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetDesiredCapacityRequest](amazon_ec2_auto_scaling/models/action_set_desired_capacity_request.py) \| [ActionSetDesiredCapacityRequestDict](amazon_ec2_auto_scaling/models/action_set_desired_capacity_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [SetDesiredCapacityErrorBody](amazon_ec2_auto_scaling/errors/set_desired_capacity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetDesiredCapacityErrorBody](amazon_ec2_auto_scaling/errors/set_desired_capacity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_instance_health(body: ActionSetInstanceHealthRequest | ActionSetInstanceHealthRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetInstanceHealthErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the health status of the specified instance. For more information, see Set up a custom health check for your Auto Scaling group in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_instance_health(
    ActionSetInstanceHealthRequest(instance_id="some example string", health_status="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetInstanceHealthErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_instance_health(
    ActionSetInstanceHealthRequest(instance_id="some example string", health_status="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetInstanceHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetInstanceHealthRequest](amazon_ec2_auto_scaling/models/action_set_instance_health_request.py) \| [ActionSetInstanceHealthRequestDict](amazon_ec2_auto_scaling/models/action_set_instance_health_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [SetInstanceHealthErrorBody](amazon_ec2_auto_scaling/errors/set_instance_health_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetInstanceHealthErrorBody](amazon_ec2_auto_scaling/errors/set_instance_health_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_instance_protection(body: ActionSetInstanceProtectionRequest | ActionSetInstanceProtectionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetInstanceProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the instance protection settings of the specified instances. This operation cannot be called on instances in a warm pool. For more information, see Use instance scale-in protection in the Amazon EC2 Auto Scaling User Guide. If you exceed your maximum limit of instance IDs, which is 50 per Auto Scaling group, the call fails.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_instance_protection(
    ActionSetInstanceProtectionRequest(
        instance_ids=["some example string"],
        auto_scaling_group_name="some example string",
        protected_from_scale_in=True,
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetInstanceProtectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_instance_protection(
    ActionSetInstanceProtectionRequest(
        instance_ids=["some example string"],
        auto_scaling_group_name="some example string",
        protected_from_scale_in=True,
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetInstanceProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetInstanceProtectionRequest](amazon_ec2_auto_scaling/models/action_set_instance_protection_request.py) \| [ActionSetInstanceProtectionRequestDict](amazon_ec2_auto_scaling/models/action_set_instance_protection_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [SetInstanceProtectionErrorBody](amazon_ec2_auto_scaling/errors/set_instance_protection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetInstanceProtectionErrorBody](amazon_ec2_auto_scaling/errors/set_instance_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_instance_refresh(body: ActionStartInstanceRefreshRequest | ActionStartInstanceRefreshRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartInstanceRefreshErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an instance refresh. This operation is part of the instance refresh feature in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group. This feature is helpful, for example, when you have a new AMI or a new user data script. You just need to create a new launch template that specifies the new AMI or user data script. Then start an instance refresh to immediately begin the process of updating instances in the group. If successful, the request's response contains a unique ID that you can use to track the progress of the instance refresh. To query its status, call the DescribeInstanceRefreshes API. To describe the instance refreshes that have already run, call the DescribeInstanceRefreshes API. To cancel an instance refresh that is in progress, use the CancelInstanceRefresh API. An instance refresh might fail for several reasons, such as EC2 launch failures, misconfigured health checks, or not ignoring or allowing the termination of instances that are in Standby state or protected from scale in. You can monitor for failed EC2 launches using the scaling activities. To find the scaling activities, call the DescribeScalingActivities API. If you enable

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_instance_refresh(
    ActionStartInstanceRefreshRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartInstanceRefreshErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_instance_refresh(
    ActionStartInstanceRefreshRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartInstanceRefreshErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionStartInstanceRefreshRequest](amazon_ec2_auto_scaling/models/action_start_instance_refresh_request.py) \| [ActionStartInstanceRefreshRequestDict](amazon_ec2_auto_scaling/models/action_start_instance_refresh_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [StartInstanceRefreshErrorBody](amazon_ec2_auto_scaling/errors/start_instance_refresh_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartInstanceRefreshErrorBody](amazon_ec2_auto_scaling/errors/start_instance_refresh_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def suspend_processes(body: ActionSuspendProcessesRequest | ActionSuspendProcessesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SuspendProcessesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Suspends the specified auto scaling processes, or all processes, for the specified Auto Scaling group. If you suspend either the Launch or Terminate process types, it can prevent other process types from functioning properly. For more information, see Suspend and resume Amazon EC2 Auto Scaling processes in the Amazon EC2 Auto Scaling User Guide. To resume processes that have been suspended, call the ResumeProcesses API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.suspend_processes(
    ActionSuspendProcessesRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuspendProcessesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.suspend_processes(
    ActionSuspendProcessesRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuspendProcessesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSuspendProcessesRequest](amazon_ec2_auto_scaling/models/action_suspend_processes_request.py) \| [ActionSuspendProcessesRequestDict](amazon_ec2_auto_scaling/models/action_suspend_processes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [SuspendProcessesErrorBody](amazon_ec2_auto_scaling/errors/suspend_processes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SuspendProcessesErrorBody](amazon_ec2_auto_scaling/errors/suspend_processes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def terminate_instance_in_auto_scaling_group(body: ActionTerminateInstanceInAutoScalingGroupRequest | ActionTerminateInstanceInAutoScalingGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TerminateInstanceInAutoScalingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Terminates the specified instance and optionally adjusts the desired group size. This operation cannot be called on instances in a warm pool. This call simply makes a termination request. The instances are not terminated immediately. When an instance is terminated, the instance status changes to terminated. You can't connect to or start an instance after you've terminated it. If you do not specify the option to decrement the desired capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are terminated. To terminate multiple instances in a single call, use the InstanceIds and AutoScalingGroupName parameters instead of InstanceId. When terminating multiple instances, the response populates Activities instead of Activity. By default, Amazon EC2 Auto Scaling balances instances across all Availability Zones. If you decrement the desired capacity, your Auto Scaling group can become unbalanced between Availability Zones. Amazon EC2 Auto Scaling tries to rebalance the group, and rebalancing might terminate instances in other zones. For more information, see Manual scaling in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.terminate_instance_in_auto_scaling_group(
    ActionTerminateInstanceInAutoScalingGroupRequest(should_decrement_desired_capacity=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TerminateInstanceInAutoScalingGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.terminate_instance_in_auto_scaling_group(
    ActionTerminateInstanceInAutoScalingGroupRequest(should_decrement_desired_capacity=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TerminateInstanceInAutoScalingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionTerminateInstanceInAutoScalingGroupRequest](amazon_ec2_auto_scaling/models/action_terminate_instance_in_auto_scaling_group_request.py) \| [ActionTerminateInstanceInAutoScalingGroupRequestDict](amazon_ec2_auto_scaling/models/action_terminate_instance_in_auto_scaling_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [TerminateInstanceInAutoScalingGroupErrorBody](amazon_ec2_auto_scaling/errors/terminate_instance_in_auto_scaling_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TerminateInstanceInAutoScalingGroupErrorBody](amazon_ec2_auto_scaling/errors/terminate_instance_in_auto_scaling_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Policy

> Source: [Policy](amazon_ec2_auto_scaling/apis/policy.py)

<details>
<summary><code>def delete_policy(body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified scaling policy. Deleting either a step scaling policy or a simple scaling policy deletes the underlying alarm action, but does not delete the alarm, even if it no longer has an associated action. For more information, see Delete a scaling policy in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.delete_policy(ActionDeletePolicyRequest(policy_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.delete_policy(
    ActionDeletePolicyRequest(policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeletePolicyRequest](amazon_ec2_auto_scaling/models/action_delete_policy_request.py) \| [ActionDeletePolicyRequestDict](amazon_ec2_auto_scaling/models/action_delete_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DeletePolicyErrorBody](amazon_ec2_auto_scaling/errors/delete_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePolicyErrorBody](amazon_ec2_auto_scaling/errors/delete_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_policies(body: ActionDescribePoliciesRequest | ActionDescribePoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the scaling policies in the account and Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.describe_policies(ActionDescribePoliciesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePoliciesErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.describe_policies(ActionDescribePoliciesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribePoliciesRequest](amazon_ec2_auto_scaling/models/action_describe_policies_request.py) \| [ActionDescribePoliciesRequestDict](amazon_ec2_auto_scaling/models/action_describe_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribePoliciesErrorBody](amazon_ec2_auto_scaling/errors/describe_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePoliciesErrorBody](amazon_ec2_auto_scaling/errors/describe_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_policy(body: ActionExecutePolicyRequest | ActionExecutePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExecutePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Executes the specified policy. This can be useful for testing the design of your scaling policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.execute_policy(ActionExecutePolicyRequest(policy_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecutePolicyErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.execute_policy(
    ActionExecutePolicyRequest(policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecutePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionExecutePolicyRequest](amazon_ec2_auto_scaling/models/action_execute_policy_request.py) \| [ActionExecutePolicyRequestDict](amazon_ec2_auto_scaling/models/action_execute_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [ExecutePolicyErrorBody](amazon_ec2_auto_scaling/errors/execute_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExecutePolicyErrorBody](amazon_ec2_auto_scaling/errors/execute_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ScalingPlanApi

> Source: [ScalingPlanApi](amazon_ec2_auto_scaling/apis/scaling_plan_api.py)

<details>
<summary><code>def create_scaling_plan(x_amz_target: XAmzTargetAutoScalingScalingPlanApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateScalingPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a scaling plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scaling_plan_api.with_raw_response.create_scaling_plan(
    XAmzTargetAutoScalingScalingPlanApi.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_CREATE_SCALING_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateScalingPlanErrorBody
```

**Async**

```python
result = await async_client.scaling_plan_api.with_raw_response.create_scaling_plan(
    XAmzTargetAutoScalingScalingPlanApi.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_CREATE_SCALING_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateScalingPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAutoScalingScalingPlanApiOrStr](amazon_ec2_auto_scaling/models/enums/x_amz_target_auto_scaling_scaling_plan_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [CreateScalingPlanErrorBody](amazon_ec2_auto_scaling/errors/create_scaling_plan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateScalingPlanErrorBody](amazon_ec2_auto_scaling/errors/create_scaling_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_scaling_plan(x_amz_target: XAmzTargetDeleteScalingPlanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteScalingPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified scaling plan. Deleting a scaling plan deletes the underlying ScalingInstruction for all of the scalable resources that are covered by the plan. If the plan has launched resources or has scaling activities in progress, you must delete those resources separately.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scaling_plan_api.with_raw_response.delete_scaling_plan(
    XAmzTargetDeleteScalingPlan.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_DELETE_SCALING_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScalingPlanErrorBody
```

**Async**

```python
result = await async_client.scaling_plan_api.with_raw_response.delete_scaling_plan(
    XAmzTargetDeleteScalingPlan.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_DELETE_SCALING_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScalingPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteScalingPlanOrStr](amazon_ec2_auto_scaling/models/enums/x_amz_target_delete_scaling_plan.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DeleteScalingPlanErrorBody](amazon_ec2_auto_scaling/errors/delete_scaling_plan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteScalingPlanErrorBody](amazon_ec2_auto_scaling/errors/delete_scaling_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_scaling_plans(x_amz_target: XAmzTargetDescribeScalingPlansOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeScalingPlansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes one or more of your scaling plans.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scaling_plan_api.with_raw_response.describe_scaling_plans(
    XAmzTargetDescribeScalingPlans.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_DESCRIBE_SCALING_PLANS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingPlansErrorBody
```

**Async**

```python
result = await async_client.scaling_plan_api.with_raw_response.describe_scaling_plans(
    XAmzTargetDescribeScalingPlans.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_DESCRIBE_SCALING_PLANS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingPlansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeScalingPlansOrStr](amazon_ec2_auto_scaling/models/enums/x_amz_target_describe_scaling_plans.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeScalingPlansErrorBody](amazon_ec2_auto_scaling/errors/describe_scaling_plans_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeScalingPlansErrorBody](amazon_ec2_auto_scaling/errors/describe_scaling_plans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_scaling_plan(x_amz_target: XAmzTargetUpdateScalingPlanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateScalingPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified scaling plan. You cannot update a scaling plan if it is in the process of being created, updated, or deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scaling_plan_api.with_raw_response.update_scaling_plan(
    XAmzTargetUpdateScalingPlan.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_UPDATE_SCALING_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScalingPlanErrorBody
```

**Async**

```python
result = await async_client.scaling_plan_api.with_raw_response.update_scaling_plan(
    XAmzTargetUpdateScalingPlan.ANY_SCALE_SCALING_PLANNER_FRONTEND_SERVICE_UPDATE_SCALING_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScalingPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateScalingPlanOrStr](amazon_ec2_auto_scaling/models/enums/x_amz_target_update_scaling_plan.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [UpdateScalingPlanErrorBody](amazon_ec2_auto_scaling/errors/update_scaling_plan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateScalingPlanErrorBody](amazon_ec2_auto_scaling/errors/update_scaling_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ScheduledAction

> Source: [ScheduledAction](amazon_ec2_auto_scaling/apis/scheduled_action.py)

<details>
<summary><code>def batch_delete_scheduled_action(body: ActionBatchDeleteScheduledActionRequest | ActionBatchDeleteScheduledActionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDeleteScheduledActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes one or more scheduled actions for the specified Auto Scaling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_action.with_raw_response.batch_delete_scheduled_action(
    ActionBatchDeleteScheduledActionRequest(
        auto_scaling_group_name="some example string", scheduled_action_names=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteScheduledActionErrorBody
```

**Async**

```python
result = await async_client.scheduled_action.with_raw_response.batch_delete_scheduled_action(
    ActionBatchDeleteScheduledActionRequest(
        auto_scaling_group_name="some example string", scheduled_action_names=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteScheduledActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionBatchDeleteScheduledActionRequest](amazon_ec2_auto_scaling/models/action_batch_delete_scheduled_action_request.py) \| [ActionBatchDeleteScheduledActionRequestDict](amazon_ec2_auto_scaling/models/action_batch_delete_scheduled_action_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [BatchDeleteScheduledActionErrorBody](amazon_ec2_auto_scaling/errors/batch_delete_scheduled_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDeleteScheduledActionErrorBody](amazon_ec2_auto_scaling/errors/batch_delete_scheduled_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_scheduled_action(body: ActionDeleteScheduledActionRequest | ActionDeleteScheduledActionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteScheduledActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified scheduled action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_action.with_raw_response.delete_scheduled_action(
    ActionDeleteScheduledActionRequest(
        auto_scaling_group_name="some example string", scheduled_action_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScheduledActionErrorBody
```

**Async**

```python
result = await async_client.scheduled_action.with_raw_response.delete_scheduled_action(
    ActionDeleteScheduledActionRequest(
        auto_scaling_group_name="some example string", scheduled_action_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScheduledActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteScheduledActionRequest](amazon_ec2_auto_scaling/models/action_delete_scheduled_action_request.py) \| [ActionDeleteScheduledActionRequestDict](amazon_ec2_auto_scaling/models/action_delete_scheduled_action_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DeleteScheduledActionErrorBody](amazon_ec2_auto_scaling/errors/delete_scheduled_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteScheduledActionErrorBody](amazon_ec2_auto_scaling/errors/delete_scheduled_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_scheduled_actions(body: ActionDescribeScheduledActionsRequest | ActionDescribeScheduledActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeScheduledActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the scheduled actions that haven't run or that have not reached their end time. To describe the scaling activities for scheduled actions that have already run, call the DescribeScalingActivities API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_action.with_raw_response.describe_scheduled_actions(ActionDescribeScheduledActionsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScheduledActionsErrorBody
```

**Async**

```python
result = await async_client.scheduled_action.with_raw_response.describe_scheduled_actions(
    ActionDescribeScheduledActionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScheduledActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeScheduledActionsRequest](amazon_ec2_auto_scaling/models/action_describe_scheduled_actions_request.py) \| [ActionDescribeScheduledActionsRequestDict](amazon_ec2_auto_scaling/models/action_describe_scheduled_actions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeScheduledActionsErrorBody](amazon_ec2_auto_scaling/errors/describe_scheduled_actions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeScheduledActionsErrorBody](amazon_ec2_auto_scaling/errors/describe_scheduled_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TrafficSource

> Source: [TrafficSource](amazon_ec2_auto_scaling/apis/traffic_source.py)

<details>
<summary><code>def attach_traffic_sources(body: ActionAttachTrafficSourcesRequest | ActionAttachTrafficSourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachTrafficSourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches one or more traffic sources to the specified Auto Scaling group. You can use any of the following as traffic sources for an Auto Scaling group: Application Load Balancer Classic Load Balancer Gateway Load Balancer Network Load Balancer VPC Lattice This operation is additive and does not detach existing traffic sources from the Auto Scaling group. After the operation completes, use the DescribeTrafficSources API to return details about the state of the attachments between traffic sources and your Auto Scaling group. To detach a traffic source from the Auto Scaling group, call the DetachTrafficSources API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traffic_source.with_raw_response.attach_traffic_sources(
    ActionAttachTrafficSourcesRequest(
        auto_scaling_group_name="some example string",
        traffic_sources=[TrafficSourceIdentifier(identifier="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachTrafficSourcesErrorBody
```

**Async**

```python
result = await async_client.traffic_source.with_raw_response.attach_traffic_sources(
    ActionAttachTrafficSourcesRequest(
        auto_scaling_group_name="some example string",
        traffic_sources=[TrafficSourceIdentifier(identifier="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachTrafficSourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAttachTrafficSourcesRequest](amazon_ec2_auto_scaling/models/action_attach_traffic_sources_request.py) \| [ActionAttachTrafficSourcesRequestDict](amazon_ec2_auto_scaling/models/action_attach_traffic_sources_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [AttachTrafficSourcesErrorBody](amazon_ec2_auto_scaling/errors/attach_traffic_sources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachTrafficSourcesErrorBody](amazon_ec2_auto_scaling/errors/attach_traffic_sources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_traffic_sources(body: ActionDescribeTrafficSourcesRequest | ActionDescribeTrafficSourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTrafficSourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the traffic sources for the specified Auto Scaling group. You can optionally provide a traffic source type. If you provide a traffic source type, then the results only include that traffic source type. If you do not provide a traffic source type, then the results include all the traffic sources for the specified Auto Scaling group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traffic_source.with_raw_response.describe_traffic_sources(
    ActionDescribeTrafficSourcesRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrafficSourcesErrorBody
```

**Async**

```python
result = await async_client.traffic_source.with_raw_response.describe_traffic_sources(
    ActionDescribeTrafficSourcesRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrafficSourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTrafficSourcesRequest](amazon_ec2_auto_scaling/models/action_describe_traffic_sources_request.py) \| [ActionDescribeTrafficSourcesRequestDict](amazon_ec2_auto_scaling/models/action_describe_traffic_sources_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeTrafficSourcesErrorBody](amazon_ec2_auto_scaling/errors/describe_traffic_sources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTrafficSourcesErrorBody](amazon_ec2_auto_scaling/errors/describe_traffic_sources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_traffic_sources(body: ActionDetachTrafficSourcesRequest | ActionDetachTrafficSourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachTrafficSourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches one or more traffic sources from the specified Auto Scaling group. When you detach a traffic source, it enters the Removing state while deregistering the instances in the group. When all instances are deregistered, then you can no longer describe the traffic source using the DescribeTrafficSources API call. The instances continue to run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traffic_source.with_raw_response.detach_traffic_sources(
    ActionDetachTrafficSourcesRequest(
        auto_scaling_group_name="some example string",
        traffic_sources=[TrafficSourceIdentifier(identifier="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachTrafficSourcesErrorBody
```

**Async**

```python
result = await async_client.traffic_source.with_raw_response.detach_traffic_sources(
    ActionDetachTrafficSourcesRequest(
        auto_scaling_group_name="some example string",
        traffic_sources=[TrafficSourceIdentifier(identifier="some example string")],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachTrafficSourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetachTrafficSourcesRequest](amazon_ec2_auto_scaling/models/action_detach_traffic_sources_request.py) \| [ActionDetachTrafficSourcesRequestDict](amazon_ec2_auto_scaling/models/action_detach_traffic_sources_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DetachTrafficSourcesErrorBody](amazon_ec2_auto_scaling/errors/detach_traffic_sources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachTrafficSourcesErrorBody](amazon_ec2_auto_scaling/errors/detach_traffic_sources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WarmPool

> Source: [WarmPool](amazon_ec2_auto_scaling/apis/warm_pool.py)

<details>
<summary><code>def delete_warm_pool(body: ActionDeleteWarmPoolRequest | ActionDeleteWarmPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteWarmPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the warm pool for the specified Auto Scaling group. For more information, see Warm pools for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.warm_pool.with_raw_response.delete_warm_pool(
    ActionDeleteWarmPoolRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWarmPoolErrorBody
```

**Async**

```python
result = await async_client.warm_pool.with_raw_response.delete_warm_pool(
    ActionDeleteWarmPoolRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWarmPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteWarmPoolRequest](amazon_ec2_auto_scaling/models/action_delete_warm_pool_request.py) \| [ActionDeleteWarmPoolRequestDict](amazon_ec2_auto_scaling/models/action_delete_warm_pool_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DeleteWarmPoolErrorBody](amazon_ec2_auto_scaling/errors/delete_warm_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteWarmPoolErrorBody](amazon_ec2_auto_scaling/errors/delete_warm_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_warm_pool(body: ActionDescribeWarmPoolRequest | ActionDescribeWarmPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeWarmPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a warm pool and its instances. For more information, see Warm pools for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.warm_pool.with_raw_response.describe_warm_pool(
    ActionDescribeWarmPoolRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeWarmPoolErrorBody
```

**Async**

```python
result = await async_client.warm_pool.with_raw_response.describe_warm_pool(
    ActionDescribeWarmPoolRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeWarmPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeWarmPoolRequest](amazon_ec2_auto_scaling/models/action_describe_warm_pool_request.py) \| [ActionDescribeWarmPoolRequestDict](amazon_ec2_auto_scaling/models/action_describe_warm_pool_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [DescribeWarmPoolErrorBody](amazon_ec2_auto_scaling/errors/describe_warm_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeWarmPoolErrorBody](amazon_ec2_auto_scaling/errors/describe_warm_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_warm_pool(body: ActionPutWarmPoolRequest | ActionPutWarmPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutWarmPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a warm pool for the specified Auto Scaling group. A warm pool is a pool of pre-initialized EC2 instances that sits alongside the Auto Scaling group. Whenever your application needs to scale out, the Auto Scaling group can draw on the warm pool to meet its new desired capacity. This operation must be called from the Region in which the Auto Scaling group was created. You can view the instances in the warm pool using the DescribeWarmPool API call. If you are no longer using a warm pool, you can delete it by calling the DeleteWarmPool API. For more information, see Warm pools for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.warm_pool.with_raw_response.put_warm_pool(
    ActionPutWarmPoolRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutWarmPoolErrorBody
```

**Async**

```python
result = await async_client.warm_pool.with_raw_response.put_warm_pool(
    ActionPutWarmPoolRequest(auto_scaling_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutWarmPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPutWarmPoolRequest](amazon_ec2_auto_scaling/models/action_put_warm_pool_request.py) \| [ActionPutWarmPoolRequestDict](amazon_ec2_auto_scaling/models/action_put_warm_pool_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_auto_scaling/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ec2_auto_scaling/core/results.py)&#91;None, [PutWarmPoolErrorBody](amazon_ec2_auto_scaling/errors/put_warm_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutWarmPoolErrorBody](amazon_ec2_auto_scaling/errors/put_warm_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_auto_scaling/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

