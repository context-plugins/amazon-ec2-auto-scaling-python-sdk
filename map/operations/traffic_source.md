<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrafficSource — operations

Accessor: `client.traffic_source` · Source: `amazon_ec2_auto_scaling/apis/traffic_source.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.traffic_source.attach_traffic_sources

- **Route**: `POST /?Action=AttachTrafficSources`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_traffic_sources(body: ActionAttachTrafficSourcesRequest | ActionAttachTrafficSourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachTrafficSourcesErrorBody]`
- **Error**: `AttachTrafficSourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAttachTrafficSourcesRequest` | `amazon_ec2_auto_scaling/models/action_attach_traffic_sources_request.py` |
| `ActionAttachTrafficSourcesRequestDict` | `amazon_ec2_auto_scaling/models/action_attach_traffic_sources_request.py` |
| `AttachTrafficSourcesErrorBody` | `amazon_ec2_auto_scaling/errors/attach_traffic_sources_error.py` |

### client.traffic_source.describe_traffic_sources

- **Route**: `POST /?Action=DescribeTrafficSources`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_traffic_sources(body: ActionDescribeTrafficSourcesRequest | ActionDescribeTrafficSourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTrafficSourcesErrorBody]`
- **Error**: `DescribeTrafficSourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTrafficSourcesRequest` | `amazon_ec2_auto_scaling/models/action_describe_traffic_sources_request.py` |
| `ActionDescribeTrafficSourcesRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_traffic_sources_request.py` |
| `DescribeTrafficSourcesErrorBody` | `amazon_ec2_auto_scaling/errors/describe_traffic_sources_error.py` |

### client.traffic_source.detach_traffic_sources

- **Route**: `POST /?Action=DetachTrafficSources`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_traffic_sources(body: ActionDetachTrafficSourcesRequest | ActionDetachTrafficSourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachTrafficSourcesErrorBody]`
- **Error**: `DetachTrafficSourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetachTrafficSourcesRequest` | `amazon_ec2_auto_scaling/models/action_detach_traffic_sources_request.py` |
| `ActionDetachTrafficSourcesRequestDict` | `amazon_ec2_auto_scaling/models/action_detach_traffic_sources_request.py` |
| `DetachTrafficSourcesErrorBody` | `amazon_ec2_auto_scaling/errors/detach_traffic_sources_error.py` |

