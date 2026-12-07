<!-- Generated file — do not edit; regenerated with the SDK. -->

# NotificationConfigurationApi — operations

Accessor: `client.notification_configuration_api` · Source: `amazon_ec2_auto_scaling/apis/notification_configuration_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notification_configuration_api.delete_notification_configuration

- **Route**: `POST /?Action=DeleteNotificationConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_notification_configuration(body: ActionDeleteNotificationConfigurationRequest | ActionDeleteNotificationConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteNotificationConfigurationErrorBody]`
- **Error**: `DeleteNotificationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteNotificationConfigurationRequest` | `amazon_ec2_auto_scaling/models/action_delete_notification_configuration_request.py` |
| `ActionDeleteNotificationConfigurationRequestDict` | `amazon_ec2_auto_scaling/models/action_delete_notification_configuration_request.py` |
| `DeleteNotificationConfigurationErrorBody` | `amazon_ec2_auto_scaling/errors/delete_notification_configuration_error.py` |

### client.notification_configuration_api.describe_notification_configurations

- **Route**: `POST /?Action=DescribeNotificationConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_notification_configurations(body: ActionDescribeNotificationConfigurationsRequest | ActionDescribeNotificationConfigurationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeNotificationConfigurationsErrorBody]`
- **Error**: `DescribeNotificationConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeNotificationConfigurationsRequest` | `amazon_ec2_auto_scaling/models/action_describe_notification_configurations_request.py` |
| `ActionDescribeNotificationConfigurationsRequestDict` | `amazon_ec2_auto_scaling/models/action_describe_notification_configurations_request.py` |
| `DescribeNotificationConfigurationsErrorBody` | `amazon_ec2_auto_scaling/errors/describe_notification_configurations_error.py` |

### client.notification_configuration_api.put_notification_configuration

- **Route**: `POST /?Action=PutNotificationConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_notification_configuration(body: ActionPutNotificationConfigurationRequest | ActionPutNotificationConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutNotificationConfigurationErrorBody]`
- **Error**: `PutNotificationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutNotificationConfigurationRequest` | `amazon_ec2_auto_scaling/models/action_put_notification_configuration_request.py` |
| `ActionPutNotificationConfigurationRequestDict` | `amazon_ec2_auto_scaling/models/action_put_notification_configuration_request.py` |
| `PutNotificationConfigurationErrorBody` | `amazon_ec2_auto_scaling/errors/put_notification_configuration_error.py` |

