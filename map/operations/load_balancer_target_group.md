<!-- Generated file — do not edit; regenerated with the SDK. -->

# LoadBalancerTargetGroup — operations

Accessor: `client.load_balancer_target_group` · Source: `amazon_ec2_auto_scaling/apis/load_balancer_target_group.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.load_balancer_target_group.attach_load_balancer_target_groups

- **Route**: `POST /?Action=AttachLoadBalancerTargetGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_load_balancer_target_groups(body: ActionAttachLoadBalancerTargetGroupsRequest | ActionAttachLoadBalancerTargetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachLoadBalancerTargetGroupsErrorBody]`
- **Error**: `AttachLoadBalancerTargetGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAttachLoadBalancerTargetGroupsRequest` | `amazon_ec2_auto_scaling/models/action_attach_load_balancer_target_groups_request.py` |
| `ActionAttachLoadBalancerTargetGroupsRequestDict` | `amazon_ec2_auto_scaling/models/action_attach_load_balancer_target_groups_request.py` |
| `AttachLoadBalancerTargetGroupsErrorBody` | `amazon_ec2_auto_scaling/errors/attach_load_balancer_target_groups_error.py` |

### client.load_balancer_target_group.describe_load_balancer_target_groups

- **Route**: `POST /?Action=DescribeLoadBalancerTargetGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_load_balancer_target_groups(body: ActionDescribeLoadBalancerTargetGroupsRequest | ActionDescribeLoadBalancerTargetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLoadBalancerTargetGroupsErrorBody]`
- **Error**: `DescribeLoadBalancerTargetGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeLoadBalancerTargetGroupsRequest` | `amazon_ec2_auto_scaling/models/action_describe_load_balancer_target_groups_request.py` |
| `ActionDescribeLoadBalancerTargetGroupsRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_load_balancer_target_groups_request.py` |
| `DescribeLoadBalancerTargetGroupsErrorBody` | `amazon_ec2_auto_scaling/errors/describe_load_balancer_target_groups_error.py` |

### client.load_balancer_target_group.detach_load_balancer_target_groups

- **Route**: `POST /?Action=DetachLoadBalancerTargetGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_load_balancer_target_groups(body: ActionDetachLoadBalancerTargetGroupsRequest | ActionDetachLoadBalancerTargetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachLoadBalancerTargetGroupsErrorBody]`
- **Error**: `DetachLoadBalancerTargetGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetachLoadBalancerTargetGroupsRequest` | `amazon_ec2_auto_scaling/models/action_detach_load_balancer_target_groups_request.py` |
| `ActionDetachLoadBalancerTargetGroupsRequestDict` | `amazon_ec2_auto_scaling/models/action_detach_load_balancer_target_groups_request.py` |
| `DetachLoadBalancerTargetGroupsErrorBody` | `amazon_ec2_auto_scaling/errors/detach_load_balancer_target_groups_error.py` |

