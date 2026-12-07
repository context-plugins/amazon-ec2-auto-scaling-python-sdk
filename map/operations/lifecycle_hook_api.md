<!-- Generated file — do not edit; regenerated with the SDK. -->

# LifecycleHookApi — operations

Accessor: `client.lifecycle_hook_api` · Source: `amazon_ec2_auto_scaling/apis/lifecycle_hook_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lifecycle_hook_api.delete_lifecycle_hook

- **Route**: `POST /?Action=DeleteLifecycleHook`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_lifecycle_hook(body: ActionDeleteLifecycleHookRequest | ActionDeleteLifecycleHookRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLifecycleHookErrorBody]`
- **Error**: `DeleteLifecycleHookErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteLifecycleHookRequest` | `amazon_ec2_auto_scaling/models/action_delete_lifecycle_hook_request.py` |
| `ActionDeleteLifecycleHookRequestDict` | `amazon_ec2_auto_scaling/models/action_delete_lifecycle_hook_request.py` |
| `DeleteLifecycleHookErrorBody` | `amazon_ec2_auto_scaling/errors/delete_lifecycle_hook_error.py` |

### client.lifecycle_hook_api.describe_lifecycle_hooks

- **Route**: `POST /?Action=DescribeLifecycleHooks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_lifecycle_hooks(body: ActionDescribeLifecycleHooksRequest | ActionDescribeLifecycleHooksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLifecycleHooksErrorBody]`
- **Error**: `DescribeLifecycleHooksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeLifecycleHooksRequest` | `amazon_ec2_auto_scaling/models/action_describe_lifecycle_hooks_request.py` |
| `ActionDescribeLifecycleHooksRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_lifecycle_hooks_request.py` |
| `DescribeLifecycleHooksErrorBody` | `amazon_ec2_auto_scaling/errors/describe_lifecycle_hooks_error.py` |

### client.lifecycle_hook_api.put_lifecycle_hook

- **Route**: `POST /?Action=PutLifecycleHook`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_lifecycle_hook(body: ActionPutLifecycleHookRequest | ActionPutLifecycleHookRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutLifecycleHookErrorBody]`
- **Error**: `PutLifecycleHookErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutLifecycleHookRequest` | `amazon_ec2_auto_scaling/models/action_put_lifecycle_hook_request.py` |
| `ActionPutLifecycleHookRequestDict` | `amazon_ec2_auto_scaling/models/action_put_lifecycle_hook_request.py` |
| `PutLifecycleHookErrorBody` | `amazon_ec2_auto_scaling/errors/put_lifecycle_hook_error.py` |

