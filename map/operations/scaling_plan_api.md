<!-- Generated file — do not edit; regenerated with the SDK. -->

# ScalingPlanApi — operations

Accessor: `client.scaling_plan_api` · Source: `amazon_ec2_auto_scaling/apis/scaling_plan_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.scaling_plan_api.create_scaling_plan

- **Route**: `POST /#CreateScalingPlan`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_scaling_plan(x_amz_target: XAmzTargetAutoScalingScalingPlanApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateScalingPlanErrorBody]`
- **Error**: `CreateScalingPlanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAutoScalingScalingPlanApiOrStr` | `amazon_ec2_auto_scaling/models/enums/x_amz_target_auto_scaling_scaling_plan_api.py` |
| `CreateScalingPlanErrorBody` | `amazon_ec2_auto_scaling/errors/create_scaling_plan_error.py` |

### client.scaling_plan_api.delete_scaling_plan

- **Route**: `POST /#DeleteScalingPlan`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_scaling_plan(x_amz_target: XAmzTargetDeleteScalingPlanOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteScalingPlanErrorBody]`
- **Error**: `DeleteScalingPlanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteScalingPlanOrStr` | `amazon_ec2_auto_scaling/models/enums/x_amz_target_delete_scaling_plan.py` |
| `DeleteScalingPlanErrorBody` | `amazon_ec2_auto_scaling/errors/delete_scaling_plan_error.py` |

### client.scaling_plan_api.describe_scaling_plans

- **Route**: `POST /#DescribeScalingPlans`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_scaling_plans(x_amz_target: XAmzTargetDescribeScalingPlansOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeScalingPlansErrorBody]`
- **Error**: `DescribeScalingPlansErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeScalingPlansOrStr` | `amazon_ec2_auto_scaling/models/enums/x_amz_target_describe_scaling_plans.py` |
| `DescribeScalingPlansErrorBody` | `amazon_ec2_auto_scaling/errors/describe_scaling_plans_error.py` |

### client.scaling_plan_api.update_scaling_plan

- **Route**: `POST /#UpdateScalingPlan`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_scaling_plan(x_amz_target: XAmzTargetUpdateScalingPlanOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateScalingPlanErrorBody]`
- **Error**: `UpdateScalingPlanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateScalingPlanOrStr` | `amazon_ec2_auto_scaling/models/enums/x_amz_target_update_scaling_plan.py` |
| `UpdateScalingPlanErrorBody` | `amazon_ec2_auto_scaling/errors/update_scaling_plan_error.py` |

