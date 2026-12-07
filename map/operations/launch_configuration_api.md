<!-- Generated file — do not edit; regenerated with the SDK. -->

# LaunchConfigurationApi — operations

Accessor: `client.launch_configuration_api` · Source: `amazon_ec2_auto_scaling/apis/launch_configuration_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.launch_configuration_api.create_launch_configuration

- **Route**: `POST /?Action=CreateLaunchConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_launch_configuration(body: ActionCreateLaunchConfigurationRequest | ActionCreateLaunchConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLaunchConfigurationErrorBody]`
- **Error**: `CreateLaunchConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateLaunchConfigurationRequest` | `amazon_ec2_auto_scaling/models/action_create_launch_configuration_request.py` |
| `ActionCreateLaunchConfigurationRequestDict` | `amazon_ec2_auto_scaling/models/action_create_launch_configuration_request.py` |
| `CreateLaunchConfigurationErrorBody` | `amazon_ec2_auto_scaling/errors/create_launch_configuration_error.py` |

### client.launch_configuration_api.delete_launch_configuration

- **Route**: `POST /?Action=DeleteLaunchConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_launch_configuration(body: ActionDeleteLaunchConfigurationRequest | ActionDeleteLaunchConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLaunchConfigurationErrorBody]`
- **Error**: `DeleteLaunchConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteLaunchConfigurationRequest` | `amazon_ec2_auto_scaling/models/action_delete_launch_configuration_request.py` |
| `ActionDeleteLaunchConfigurationRequestDict` | `amazon_ec2_auto_scaling/models/action_delete_launch_configuration_request.py` |
| `DeleteLaunchConfigurationErrorBody` | `amazon_ec2_auto_scaling/errors/delete_launch_configuration_error.py` |

### client.launch_configuration_api.describe_launch_configurations

- **Route**: `POST /?Action=DescribeLaunchConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_launch_configurations(body: ActionDescribeLaunchConfigurationsRequest | ActionDescribeLaunchConfigurationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLaunchConfigurationsErrorBody]`
- **Error**: `DescribeLaunchConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeLaunchConfigurationsRequest` | `amazon_ec2_auto_scaling/models/action_describe_launch_configurations_request.py` |
| `ActionDescribeLaunchConfigurationsRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_launch_configurations_request.py` |
| `DescribeLaunchConfigurationsErrorBody` | `amazon_ec2_auto_scaling/errors/describe_launch_configurations_error.py` |

