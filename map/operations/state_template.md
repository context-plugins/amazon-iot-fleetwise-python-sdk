<!-- Generated file — do not edit; regenerated with the SDK. -->

# StateTemplate — operations

Accessor: `client.state_template` · Source: `amazon_iot_fleetwise/apis/state_template.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.state_template.create_state_template

- **Route**: `POST /#CreateStateTemplate`
- **Auth**: `sigv4`
- **Signature**: `def create_state_template(x_amz_target: XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateStateTemplateErrorBody]`
- **Error**: `CreateStateTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_aws_io_t_fleet_wise_state_template_api.py` |
| `CreateStateTemplateErrorBody` | `amazon_iot_fleetwise/errors/create_state_template_error.py` |

### client.state_template.delete_state_template

- **Route**: `POST /#DeleteStateTemplate`
- **Auth**: `sigv4`
- **Signature**: `def delete_state_template(x_amz_target: XAmzTargetDeleteStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStateTemplateErrorBody]`
- **Error**: `DeleteStateTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteStateTemplateOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_delete_state_template.py` |
| `DeleteStateTemplateErrorBody` | `amazon_iot_fleetwise/errors/delete_state_template_error.py` |

### client.state_template.get_state_template

- **Route**: `POST /#GetStateTemplate`
- **Auth**: `sigv4`
- **Signature**: `def get_state_template(x_amz_target: XAmzTargetGetStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetStateTemplateErrorBody]`
- **Error**: `GetStateTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetStateTemplateOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_get_state_template.py` |
| `GetStateTemplateErrorBody` | `amazon_iot_fleetwise/errors/get_state_template_error.py` |

### client.state_template.list_state_templates

- **Route**: `POST /#ListStateTemplates`
- **Auth**: `sigv4`
- **Signature**: `def list_state_templates(x_amz_target: XAmzTargetListStateTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStateTemplatesErrorBody]`
- **Error**: `ListStateTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListStateTemplatesOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_state_templates.py` |
| `ListStateTemplatesErrorBody` | `amazon_iot_fleetwise/errors/list_state_templates_error.py` |

### client.state_template.update_state_template

- **Route**: `POST /#UpdateStateTemplate`
- **Auth**: `sigv4`
- **Signature**: `def update_state_template(x_amz_target: XAmzTargetUpdateStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateStateTemplateErrorBody]`
- **Error**: `UpdateStateTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateStateTemplateOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_update_state_template.py` |
| `UpdateStateTemplateErrorBody` | `amazon_iot_fleetwise/errors/update_state_template_error.py` |

