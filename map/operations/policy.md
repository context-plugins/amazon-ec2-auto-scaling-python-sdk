<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policy — operations

Accessor: `client.policy` · Source: `amazon_ec2_auto_scaling/apis/policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policy.delete_policy

- **Route**: `POST /?Action=DeletePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_policy(body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePolicyErrorBody]`
- **Error**: `DeletePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeletePolicyRequest` | `amazon_ec2_auto_scaling/models/action_delete_policy_request.py` |
| `ActionDeletePolicyRequestDict` | `amazon_ec2_auto_scaling/models/action_delete_policy_request.py` |
| `DeletePolicyErrorBody` | `amazon_ec2_auto_scaling/errors/delete_policy_error.py` |

### client.policy.describe_policies

- **Route**: `POST /?Action=DescribePolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_policies(body: ActionDescribePoliciesRequest | ActionDescribePoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePoliciesErrorBody]`
- **Error**: `DescribePoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribePoliciesRequest` | `amazon_ec2_auto_scaling/models/action_describe_policies_request.py` |
| `ActionDescribePoliciesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_policies_request.py` |
| `DescribePoliciesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_policies_error.py` |

### client.policy.execute_policy

- **Route**: `POST /?Action=ExecutePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def execute_policy(body: ActionExecutePolicyRequest | ActionExecutePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExecutePolicyErrorBody]`
- **Error**: `ExecutePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionExecutePolicyRequest` | `amazon_ec2_auto_scaling/models/action_execute_policy_request.py` |
| `ActionExecutePolicyRequestDict` | `amazon_ec2_auto_scaling/models/action_execute_policy_request.py` |
| `ExecutePolicyErrorBody` | `amazon_ec2_auto_scaling/errors/execute_policy_error.py` |

