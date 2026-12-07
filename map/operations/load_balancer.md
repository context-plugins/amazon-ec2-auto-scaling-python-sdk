<!-- Generated file — do not edit; regenerated with the SDK. -->

# LoadBalancer — operations

Accessor: `client.load_balancer` · Source: `amazon_ec2_auto_scaling/apis/load_balancer.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.load_balancer.attach_load_balancers

- **Route**: `POST /?Action=AttachLoadBalancers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_load_balancers(body: ActionAttachLoadBalancersRequest | ActionAttachLoadBalancersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachLoadBalancersErrorBody]`
- **Error**: `AttachLoadBalancersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAttachLoadBalancersRequest` | `amazon_ec2_auto_scaling/models/action_attach_load_balancers_request.py` |
| `ActionAttachLoadBalancersRequestDict` | `amazon_ec2_auto_scaling/models/action_attach_load_balancers_request.py` |
| `AttachLoadBalancersErrorBody` | `amazon_ec2_auto_scaling/errors/attach_load_balancers_error.py` |

### client.load_balancer.describe_load_balancers

- **Route**: `POST /?Action=DescribeLoadBalancers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_load_balancers(body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLoadBalancersErrorBody]`
- **Error**: `DescribeLoadBalancersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeLoadBalancersRequest` | `amazon_ec2_auto_scaling/models/action_describe_load_balancers_request.py` |
| `ActionDescribeLoadBalancersRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_load_balancers_request.py` |
| `DescribeLoadBalancersErrorBody` | `amazon_ec2_auto_scaling/errors/describe_load_balancers_error.py` |

### client.load_balancer.detach_load_balancers

- **Route**: `POST /?Action=DetachLoadBalancers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_load_balancers(body: ActionDetachLoadBalancersRequest | ActionDetachLoadBalancersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachLoadBalancersErrorBody]`
- **Error**: `DetachLoadBalancersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetachLoadBalancersRequest` | `amazon_ec2_auto_scaling/models/action_detach_load_balancers_request.py` |
| `ActionDetachLoadBalancersRequestDict` | `amazon_ec2_auto_scaling/models/action_detach_load_balancers_request.py` |
| `DetachLoadBalancersErrorBody` | `amazon_ec2_auto_scaling/errors/detach_load_balancers_error.py` |

