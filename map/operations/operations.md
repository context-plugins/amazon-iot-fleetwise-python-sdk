<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_iot_fleetwise/apis/operations.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.get_encryption_configuration

- **Route**: `POST /#GetEncryptionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def get_encryption_configuration(x_amz_target: XAmzTargetAwsIoTFleetWiseOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEncryptionConfigurationErrorBody]`
- **Error**: `GetEncryptionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsIoTFleetWiseOperationsApiOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_aws_io_t_fleet_wise_operations_api.py` |
| `GetEncryptionConfigurationErrorBody` | `amazon_iot_fleetwise/errors/get_encryption_configuration_error.py` |

### client.operations.put_encryption_configuration

- **Route**: `POST /#PutEncryptionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def put_encryption_configuration(x_amz_target: XAmzTargetPutEncryptionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutEncryptionConfigurationErrorBody]`
- **Error**: `PutEncryptionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutEncryptionConfigurationOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_put_encryption_configuration.py` |
| `PutEncryptionConfigurationErrorBody` | `amazon_iot_fleetwise/errors/put_encryption_configuration_error.py` |

