<!-- Generated file — do not edit; regenerated with the SDK. -->

# ScheduledAction — operations

Accessor: `client.scheduled_action` · Source: `amazon_ec2_auto_scaling/apis/scheduled_action.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.scheduled_action.batch_delete_scheduled_action

- **Route**: `POST /?Action=BatchDeleteScheduledAction`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_delete_scheduled_action(body: ActionBatchDeleteScheduledActionRequest | ActionBatchDeleteScheduledActionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDeleteScheduledActionErrorBody]`
- **Error**: `BatchDeleteScheduledActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionBatchDeleteScheduledActionRequest` | `amazon_ec2_auto_scaling/models/action_batch_delete_scheduled_action_request.py` |
| `ActionBatchDeleteScheduledActionRequestDict` | `amazon_ec2_auto_scaling/models/action_batch_delete_scheduled_action_request.py` |
| `BatchDeleteScheduledActionErrorBody` | `amazon_ec2_auto_scaling/errors/batch_delete_scheduled_action_error.py` |

### client.scheduled_action.delete_scheduled_action

- **Route**: `POST /?Action=DeleteScheduledAction`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_scheduled_action(body: ActionDeleteScheduledActionRequest | ActionDeleteScheduledActionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteScheduledActionErrorBody]`
- **Error**: `DeleteScheduledActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteScheduledActionRequest` | `amazon_ec2_auto_scaling/models/action_delete_scheduled_action_request.py` |
| `ActionDeleteScheduledActionRequestDict` | `amazon_ec2_auto_scaling/models/action_delete_scheduled_action_request.py` |
| `DeleteScheduledActionErrorBody` | `amazon_ec2_auto_scaling/errors/delete_scheduled_action_error.py` |

### client.scheduled_action.describe_scheduled_actions

- **Route**: `POST /?Action=DescribeScheduledActions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_scheduled_actions(body: ActionDescribeScheduledActionsRequest | ActionDescribeScheduledActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeScheduledActionsErrorBody]`
- **Error**: `DescribeScheduledActionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeScheduledActionsRequest` | `amazon_ec2_auto_scaling/models/action_describe_scheduled_actions_request.py` |
| `ActionDescribeScheduledActionsRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_scheduled_actions_request.py` |
| `DescribeScheduledActionsErrorBody` | `amazon_ec2_auto_scaling/errors/describe_scheduled_actions_error.py` |

