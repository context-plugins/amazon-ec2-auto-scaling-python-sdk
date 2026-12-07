<!-- Generated file — do not edit; regenerated with the SDK. -->

# WarmPool — operations

Accessor: `client.warm_pool` · Source: `amazon_ec2_auto_scaling/apis/warm_pool.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.warm_pool.delete_warm_pool

- **Route**: `POST /?Action=DeleteWarmPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_warm_pool(body: ActionDeleteWarmPoolRequest | ActionDeleteWarmPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteWarmPoolErrorBody]`
- **Error**: `DeleteWarmPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteWarmPoolRequest` | `amazon_ec2_auto_scaling/models/action_delete_warm_pool_request.py` |
| `ActionDeleteWarmPoolRequestDict` | `amazon_ec2_auto_scaling/models/action_delete_warm_pool_request.py` |
| `DeleteWarmPoolErrorBody` | `amazon_ec2_auto_scaling/errors/delete_warm_pool_error.py` |

### client.warm_pool.describe_warm_pool

- **Route**: `POST /?Action=DescribeWarmPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_warm_pool(body: ActionDescribeWarmPoolRequest | ActionDescribeWarmPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeWarmPoolErrorBody]`
- **Error**: `DescribeWarmPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeWarmPoolRequest` | `amazon_ec2_auto_scaling/models/action_describe_warm_pool_request.py` |
| `ActionDescribeWarmPoolRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_warm_pool_request.py` |
| `DescribeWarmPoolErrorBody` | `amazon_ec2_auto_scaling/errors/describe_warm_pool_error.py` |

### client.warm_pool.put_warm_pool

- **Route**: `POST /?Action=PutWarmPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_warm_pool(body: ActionPutWarmPoolRequest | ActionPutWarmPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutWarmPoolErrorBody]`
- **Error**: `PutWarmPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutWarmPoolRequest` | `amazon_ec2_auto_scaling/models/action_put_warm_pool_request.py` |
| `ActionPutWarmPoolRequestDict` | `amazon_ec2_auto_scaling/models/action_put_warm_pool_request.py` |
| `PutWarmPoolErrorBody` | `amazon_ec2_auto_scaling/errors/put_warm_pool_error.py` |

