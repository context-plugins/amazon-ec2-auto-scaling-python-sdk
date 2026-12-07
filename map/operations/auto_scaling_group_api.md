<!-- Generated file — do not edit; regenerated with the SDK. -->

# AutoScalingGroupApi — operations

Accessor: `client.auto_scaling_group_api` · Source: `amazon_ec2_auto_scaling/apis/auto_scaling_group_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.auto_scaling_group_api.create_auto_scaling_group

- **Route**: `POST /?Action=CreateAutoScalingGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_auto_scaling_group(body: ActionCreateAutoScalingGroupRequest | ActionCreateAutoScalingGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAutoScalingGroupErrorBody]`
- **Error**: `CreateAutoScalingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateAutoScalingGroupRequest` | `amazon_ec2_auto_scaling/models/action_create_auto_scaling_group_request.py` |
| `ActionCreateAutoScalingGroupRequestDict` | `amazon_ec2_auto_scaling/models/action_create_auto_scaling_group_request.py` |
| `CreateAutoScalingGroupErrorBody` | `amazon_ec2_auto_scaling/errors/create_auto_scaling_group_error.py` |

### client.auto_scaling_group_api.delete_auto_scaling_group

- **Route**: `POST /?Action=DeleteAutoScalingGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_auto_scaling_group(body: ActionDeleteAutoScalingGroupRequest | ActionDeleteAutoScalingGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAutoScalingGroupErrorBody]`
- **Error**: `DeleteAutoScalingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteAutoScalingGroupRequest` | `amazon_ec2_auto_scaling/models/action_delete_auto_scaling_group_request.py` |
| `ActionDeleteAutoScalingGroupRequestDict` | `amazon_ec2_auto_scaling/models/action_delete_auto_scaling_group_request.py` |
| `DeleteAutoScalingGroupErrorBody` | `amazon_ec2_auto_scaling/errors/delete_auto_scaling_group_error.py` |

### client.auto_scaling_group_api.describe_auto_scaling_groups

- **Route**: `POST /?Action=DescribeAutoScalingGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_auto_scaling_groups(body: ActionDescribeAutoScalingGroupsRequest | ActionDescribeAutoScalingGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAutoScalingGroupsErrorBody]`
- **Error**: `DescribeAutoScalingGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeAutoScalingGroupsRequest` | `amazon_ec2_auto_scaling/models/action_describe_auto_scaling_groups_request.py` |
| `ActionDescribeAutoScalingGroupsRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_auto_scaling_groups_request.py` |
| `DescribeAutoScalingGroupsErrorBody` | `amazon_ec2_auto_scaling/errors/describe_auto_scaling_groups_error.py` |

### client.auto_scaling_group_api.update_auto_scaling_group

- **Route**: `POST /?Action=UpdateAutoScalingGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_auto_scaling_group(body: ActionUpdateAutoScalingGroupRequest | ActionUpdateAutoScalingGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAutoScalingGroupErrorBody]`
- **Error**: `UpdateAutoScalingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateAutoScalingGroupRequest` | `amazon_ec2_auto_scaling/models/action_update_auto_scaling_group_request.py` |
| `ActionUpdateAutoScalingGroupRequestDict` | `amazon_ec2_auto_scaling/models/action_update_auto_scaling_group_request.py` |
| `UpdateAutoScalingGroupErrorBody` | `amazon_ec2_auto_scaling/errors/update_auto_scaling_group_error.py` |

