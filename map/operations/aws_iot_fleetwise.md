<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsIotFleetwise — operations

Accessor: `client.aws_iot_fleetwise` · Source: `amazon_iot_fleetwise/apis/aws_iot_fleetwise.py` · 50 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_iot_fleetwise.associate_vehicle_fleet

- **Route**: `POST /#AssociateVehicleFleet`
- **Auth**: `sigv4`
- **Signature**: `def associate_vehicle_fleet(x_amz_target: XAmzTargetAssociateVehicleFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateVehicleFleetErrorBody]`
- **Error**: `AssociateVehicleFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateVehicleFleetOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_associate_vehicle_fleet.py` |
| `AssociateVehicleFleetErrorBody` | `amazon_iot_fleetwise/errors/associate_vehicle_fleet_error.py` |

### client.aws_iot_fleetwise.batch_create_vehicle

- **Route**: `POST /#BatchCreateVehicle`
- **Auth**: `sigv4`
- **Signature**: `def batch_create_vehicle(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchCreateVehicleErrorBody]`
- **Error**: `BatchCreateVehicleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target.py` |
| `BatchCreateVehicleErrorBody` | `amazon_iot_fleetwise/errors/batch_create_vehicle_error.py` |

### client.aws_iot_fleetwise.batch_update_vehicle

- **Route**: `POST /#BatchUpdateVehicle`
- **Auth**: `sigv4`
- **Signature**: `def batch_update_vehicle(x_amz_target: XAmzTargetBatchUpdateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchUpdateVehicleErrorBody]`
- **Error**: `BatchUpdateVehicleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchUpdateVehicleOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_batch_update_vehicle.py` |
| `BatchUpdateVehicleErrorBody` | `amazon_iot_fleetwise/errors/batch_update_vehicle_error.py` |

### client.aws_iot_fleetwise.create_campaign

- **Route**: `POST /#CreateCampaign`
- **Auth**: `sigv4`
- **Signature**: `def create_campaign(x_amz_target: XAmzTargetCreateCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCampaignErrorBody]`
- **Error**: `CreateCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCampaignOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_create_campaign.py` |
| `CreateCampaignErrorBody` | `amazon_iot_fleetwise/errors/create_campaign_error.py` |

### client.aws_iot_fleetwise.create_decoder_manifest

- **Route**: `POST /#CreateDecoderManifest`
- **Auth**: `sigv4`
- **Signature**: `def create_decoder_manifest(x_amz_target: XAmzTargetCreateDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDecoderManifestErrorBody]`
- **Error**: `CreateDecoderManifestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDecoderManifestOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_create_decoder_manifest.py` |
| `CreateDecoderManifestErrorBody` | `amazon_iot_fleetwise/errors/create_decoder_manifest_error.py` |

### client.aws_iot_fleetwise.create_fleet

- **Route**: `POST /#CreateFleet`
- **Auth**: `sigv4`
- **Signature**: `def create_fleet(x_amz_target: XAmzTargetCreateFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateFleetErrorBody]`
- **Error**: `CreateFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateFleetOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_create_fleet.py` |
| `CreateFleetErrorBody` | `amazon_iot_fleetwise/errors/create_fleet_error.py` |

### client.aws_iot_fleetwise.create_model_manifest

- **Route**: `POST /#CreateModelManifest`
- **Auth**: `sigv4`
- **Signature**: `def create_model_manifest(x_amz_target: XAmzTargetCreateModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateModelManifestErrorBody]`
- **Error**: `CreateModelManifestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateModelManifestOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_create_model_manifest.py` |
| `CreateModelManifestErrorBody` | `amazon_iot_fleetwise/errors/create_model_manifest_error.py` |

### client.aws_iot_fleetwise.create_signal_catalog

- **Route**: `POST /#CreateSignalCatalog`
- **Auth**: `sigv4`
- **Signature**: `def create_signal_catalog(x_amz_target: XAmzTargetCreateSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateSignalCatalogErrorBody]`
- **Error**: `CreateSignalCatalogErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateSignalCatalogOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_create_signal_catalog.py` |
| `CreateSignalCatalogErrorBody` | `amazon_iot_fleetwise/errors/create_signal_catalog_error.py` |

### client.aws_iot_fleetwise.create_vehicle

- **Route**: `POST /#CreateVehicle`
- **Auth**: `sigv4`
- **Signature**: `def create_vehicle(x_amz_target: XAmzTargetCreateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateVehicleErrorBody]`
- **Error**: `CreateVehicleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateVehicleOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_create_vehicle.py` |
| `CreateVehicleErrorBody` | `amazon_iot_fleetwise/errors/create_vehicle_error.py` |

### client.aws_iot_fleetwise.delete_campaign

- **Route**: `POST /#DeleteCampaign`
- **Auth**: `sigv4`
- **Signature**: `def delete_campaign(x_amz_target: XAmzTargetDeleteCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCampaignErrorBody]`
- **Error**: `DeleteCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCampaignOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_delete_campaign.py` |
| `DeleteCampaignErrorBody` | `amazon_iot_fleetwise/errors/delete_campaign_error.py` |

### client.aws_iot_fleetwise.delete_decoder_manifest

- **Route**: `POST /#DeleteDecoderManifest`
- **Auth**: `sigv4`
- **Signature**: `def delete_decoder_manifest(x_amz_target: XAmzTargetDeleteDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDecoderManifestErrorBody]`
- **Error**: `DeleteDecoderManifestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDecoderManifestOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_delete_decoder_manifest.py` |
| `DeleteDecoderManifestErrorBody` | `amazon_iot_fleetwise/errors/delete_decoder_manifest_error.py` |

### client.aws_iot_fleetwise.delete_fleet

- **Route**: `POST /#DeleteFleet`
- **Auth**: `sigv4`
- **Signature**: `def delete_fleet(x_amz_target: XAmzTargetDeleteFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFleetErrorBody]`
- **Error**: `DeleteFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFleetOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_delete_fleet.py` |
| `DeleteFleetErrorBody` | `amazon_iot_fleetwise/errors/delete_fleet_error.py` |

### client.aws_iot_fleetwise.delete_model_manifest

- **Route**: `POST /#DeleteModelManifest`
- **Auth**: `sigv4`
- **Signature**: `def delete_model_manifest(x_amz_target: XAmzTargetDeleteModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteModelManifestErrorBody]`
- **Error**: `DeleteModelManifestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteModelManifestOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_delete_model_manifest.py` |
| `DeleteModelManifestErrorBody` | `amazon_iot_fleetwise/errors/delete_model_manifest_error.py` |

### client.aws_iot_fleetwise.delete_signal_catalog

- **Route**: `POST /#DeleteSignalCatalog`
- **Auth**: `sigv4`
- **Signature**: `def delete_signal_catalog(x_amz_target: XAmzTargetDeleteSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSignalCatalogErrorBody]`
- **Error**: `DeleteSignalCatalogErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteSignalCatalogOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_delete_signal_catalog.py` |
| `DeleteSignalCatalogErrorBody` | `amazon_iot_fleetwise/errors/delete_signal_catalog_error.py` |

### client.aws_iot_fleetwise.delete_vehicle

- **Route**: `POST /#DeleteVehicle`
- **Auth**: `sigv4`
- **Signature**: `def delete_vehicle(x_amz_target: XAmzTargetDeleteVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteVehicleErrorBody]`
- **Error**: `DeleteVehicleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteVehicleOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_delete_vehicle.py` |
| `DeleteVehicleErrorBody` | `amazon_iot_fleetwise/errors/delete_vehicle_error.py` |

### client.aws_iot_fleetwise.disassociate_vehicle_fleet

- **Route**: `POST /#DisassociateVehicleFleet`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_vehicle_fleet(x_amz_target: XAmzTargetDisassociateVehicleFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateVehicleFleetErrorBody]`
- **Error**: `DisassociateVehicleFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateVehicleFleetOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_disassociate_vehicle_fleet.py` |
| `DisassociateVehicleFleetErrorBody` | `amazon_iot_fleetwise/errors/disassociate_vehicle_fleet_error.py` |

### client.aws_iot_fleetwise.get_campaign

- **Route**: `POST /#GetCampaign`
- **Auth**: `sigv4`
- **Signature**: `def get_campaign(x_amz_target: XAmzTargetGetCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCampaignErrorBody]`
- **Error**: `GetCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCampaignOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_get_campaign.py` |
| `GetCampaignErrorBody` | `amazon_iot_fleetwise/errors/get_campaign_error.py` |

### client.aws_iot_fleetwise.get_decoder_manifest

- **Route**: `POST /#GetDecoderManifest`
- **Auth**: `sigv4`
- **Signature**: `def get_decoder_manifest(x_amz_target: XAmzTargetGetDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDecoderManifestErrorBody]`
- **Error**: `GetDecoderManifestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDecoderManifestOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_get_decoder_manifest.py` |
| `GetDecoderManifestErrorBody` | `amazon_iot_fleetwise/errors/get_decoder_manifest_error.py` |

### client.aws_iot_fleetwise.get_fleet

- **Route**: `POST /#GetFleet`
- **Auth**: `sigv4`
- **Signature**: `def get_fleet(x_amz_target: XAmzTargetGetFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetFleetErrorBody]`
- **Error**: `GetFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetFleetOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_get_fleet.py` |
| `GetFleetErrorBody` | `amazon_iot_fleetwise/errors/get_fleet_error.py` |

### client.aws_iot_fleetwise.get_logging_options

- **Route**: `POST /#GetLoggingOptions`
- **Auth**: `sigv4`
- **Signature**: `def get_logging_options(x_amz_target: XAmzTargetGetLoggingOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLoggingOptionsErrorBody]`
- **Error**: `GetLoggingOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLoggingOptionsOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_get_logging_options.py` |
| `GetLoggingOptionsErrorBody` | `amazon_iot_fleetwise/errors/get_logging_options_error.py` |

### client.aws_iot_fleetwise.get_model_manifest

- **Route**: `POST /#GetModelManifest`
- **Auth**: `sigv4`
- **Signature**: `def get_model_manifest(x_amz_target: XAmzTargetGetModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetModelManifestErrorBody]`
- **Error**: `GetModelManifestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetModelManifestOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_get_model_manifest.py` |
| `GetModelManifestErrorBody` | `amazon_iot_fleetwise/errors/get_model_manifest_error.py` |

### client.aws_iot_fleetwise.get_register_account_status

- **Route**: `POST /#GetRegisterAccountStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_register_account_status(x_amz_target: XAmzTargetGetRegisterAccountStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRegisterAccountStatusErrorBody]`
- **Error**: `GetRegisterAccountStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRegisterAccountStatusOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_get_register_account_status.py` |
| `GetRegisterAccountStatusErrorBody` | `amazon_iot_fleetwise/errors/get_register_account_status_error.py` |

### client.aws_iot_fleetwise.get_signal_catalog

- **Route**: `POST /#GetSignalCatalog`
- **Auth**: `sigv4`
- **Signature**: `def get_signal_catalog(x_amz_target: XAmzTargetGetSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSignalCatalogErrorBody]`
- **Error**: `GetSignalCatalogErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSignalCatalogOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_get_signal_catalog.py` |
| `GetSignalCatalogErrorBody` | `amazon_iot_fleetwise/errors/get_signal_catalog_error.py` |

### client.aws_iot_fleetwise.get_vehicle

- **Route**: `POST /#GetVehicle`
- **Auth**: `sigv4`
- **Signature**: `def get_vehicle(x_amz_target: XAmzTargetGetVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetVehicleErrorBody]`
- **Error**: `GetVehicleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetVehicleOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_get_vehicle.py` |
| `GetVehicleErrorBody` | `amazon_iot_fleetwise/errors/get_vehicle_error.py` |

### client.aws_iot_fleetwise.get_vehicle_status

- **Route**: `POST /#GetVehicleStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_vehicle_status(x_amz_target: XAmzTargetGetVehicleStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetVehicleStatusErrorBody]`
- **Error**: `GetVehicleStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetVehicleStatusOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_get_vehicle_status.py` |
| `GetVehicleStatusErrorBody` | `amazon_iot_fleetwise/errors/get_vehicle_status_error.py` |

### client.aws_iot_fleetwise.import_decoder_manifest

- **Route**: `POST /#ImportDecoderManifest`
- **Auth**: `sigv4`
- **Signature**: `def import_decoder_manifest(x_amz_target: XAmzTargetImportDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ImportDecoderManifestErrorBody]`
- **Error**: `ImportDecoderManifestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetImportDecoderManifestOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_import_decoder_manifest.py` |
| `ImportDecoderManifestErrorBody` | `amazon_iot_fleetwise/errors/import_decoder_manifest_error.py` |

### client.aws_iot_fleetwise.import_signal_catalog

- **Route**: `POST /#ImportSignalCatalog`
- **Auth**: `sigv4`
- **Signature**: `def import_signal_catalog(x_amz_target: XAmzTargetImportSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ImportSignalCatalogErrorBody]`
- **Error**: `ImportSignalCatalogErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetImportSignalCatalogOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_import_signal_catalog.py` |
| `ImportSignalCatalogErrorBody` | `amazon_iot_fleetwise/errors/import_signal_catalog_error.py` |

### client.aws_iot_fleetwise.list_campaigns

- **Route**: `POST /#ListCampaigns`
- **Auth**: `sigv4`
- **Signature**: `def list_campaigns(x_amz_target: XAmzTargetListCampaignsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCampaignsErrorBody]`
- **Error**: `ListCampaignsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCampaignsOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_campaigns.py` |
| `ListCampaignsErrorBody` | `amazon_iot_fleetwise/errors/list_campaigns_error.py` |

### client.aws_iot_fleetwise.list_decoder_manifest_network_interfaces

- **Route**: `POST /#ListDecoderManifestNetworkInterfaces`
- **Auth**: `sigv4`
- **Signature**: `def list_decoder_manifest_network_interfaces(x_amz_target: XAmzTargetListDecoderManifestNetworkInterfacesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDecoderManifestNetworkInterfacesErrorBody]`
- **Error**: `ListDecoderManifestNetworkInterfacesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDecoderManifestNetworkInterfacesOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_decoder_manifest_network_interfaces.py` |
| `ListDecoderManifestNetworkInterfacesErrorBody` | `amazon_iot_fleetwise/errors/list_decoder_manifest_network_interfaces_error.py` |

### client.aws_iot_fleetwise.list_decoder_manifest_signals

- **Route**: `POST /#ListDecoderManifestSignals`
- **Auth**: `sigv4`
- **Signature**: `def list_decoder_manifest_signals(x_amz_target: XAmzTargetListDecoderManifestSignalsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDecoderManifestSignalsErrorBody]`
- **Error**: `ListDecoderManifestSignalsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDecoderManifestSignalsOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_decoder_manifest_signals.py` |
| `ListDecoderManifestSignalsErrorBody` | `amazon_iot_fleetwise/errors/list_decoder_manifest_signals_error.py` |

### client.aws_iot_fleetwise.list_decoder_manifests

- **Route**: `POST /#ListDecoderManifests`
- **Auth**: `sigv4`
- **Signature**: `def list_decoder_manifests(x_amz_target: XAmzTargetListDecoderManifestsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDecoderManifestsErrorBody]`
- **Error**: `ListDecoderManifestsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDecoderManifestsOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_decoder_manifests.py` |
| `ListDecoderManifestsErrorBody` | `amazon_iot_fleetwise/errors/list_decoder_manifests_error.py` |

### client.aws_iot_fleetwise.list_fleets

- **Route**: `POST /#ListFleets`
- **Auth**: `sigv4`
- **Signature**: `def list_fleets(x_amz_target: XAmzTargetListFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFleetsErrorBody]`
- **Error**: `ListFleetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFleetsOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_fleets.py` |
| `ListFleetsErrorBody` | `amazon_iot_fleetwise/errors/list_fleets_error.py` |

### client.aws_iot_fleetwise.list_fleets_for_vehicle

- **Route**: `POST /#ListFleetsForVehicle`
- **Auth**: `sigv4`
- **Signature**: `def list_fleets_for_vehicle(x_amz_target: XAmzTargetListFleetsForVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFleetsForVehicleErrorBody]`
- **Error**: `ListFleetsForVehicleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFleetsForVehicleOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_fleets_for_vehicle.py` |
| `ListFleetsForVehicleErrorBody` | `amazon_iot_fleetwise/errors/list_fleets_for_vehicle_error.py` |

### client.aws_iot_fleetwise.list_model_manifest_nodes

- **Route**: `POST /#ListModelManifestNodes`
- **Auth**: `sigv4`
- **Signature**: `def list_model_manifest_nodes(x_amz_target: XAmzTargetListModelManifestNodesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListModelManifestNodesErrorBody]`
- **Error**: `ListModelManifestNodesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListModelManifestNodesOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_model_manifest_nodes.py` |
| `ListModelManifestNodesErrorBody` | `amazon_iot_fleetwise/errors/list_model_manifest_nodes_error.py` |

### client.aws_iot_fleetwise.list_model_manifests

- **Route**: `POST /#ListModelManifests`
- **Auth**: `sigv4`
- **Signature**: `def list_model_manifests(x_amz_target: XAmzTargetListModelManifestsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListModelManifestsErrorBody]`
- **Error**: `ListModelManifestsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListModelManifestsOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_model_manifests.py` |
| `ListModelManifestsErrorBody` | `amazon_iot_fleetwise/errors/list_model_manifests_error.py` |

### client.aws_iot_fleetwise.list_signal_catalog_nodes

- **Route**: `POST /#ListSignalCatalogNodes`
- **Auth**: `sigv4`
- **Signature**: `def list_signal_catalog_nodes(x_amz_target: XAmzTargetListSignalCatalogNodesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSignalCatalogNodesErrorBody]`
- **Error**: `ListSignalCatalogNodesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSignalCatalogNodesOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_signal_catalog_nodes.py` |
| `ListSignalCatalogNodesErrorBody` | `amazon_iot_fleetwise/errors/list_signal_catalog_nodes_error.py` |

### client.aws_iot_fleetwise.list_signal_catalogs

- **Route**: `POST /#ListSignalCatalogs`
- **Auth**: `sigv4`
- **Signature**: `def list_signal_catalogs(x_amz_target: XAmzTargetListSignalCatalogsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSignalCatalogsErrorBody]`
- **Error**: `ListSignalCatalogsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSignalCatalogsOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_signal_catalogs.py` |
| `ListSignalCatalogsErrorBody` | `amazon_iot_fleetwise/errors/list_signal_catalogs_error.py` |

### client.aws_iot_fleetwise.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_iot_fleetwise/errors/list_tags_for_resource_error.py` |

### client.aws_iot_fleetwise.list_vehicles

- **Route**: `POST /#ListVehicles`
- **Auth**: `sigv4`
- **Signature**: `def list_vehicles(x_amz_target: XAmzTargetListVehiclesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListVehiclesErrorBody]`
- **Error**: `ListVehiclesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListVehiclesOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_vehicles.py` |
| `ListVehiclesErrorBody` | `amazon_iot_fleetwise/errors/list_vehicles_error.py` |

### client.aws_iot_fleetwise.list_vehicles_in_fleet

- **Route**: `POST /#ListVehiclesInFleet`
- **Auth**: `sigv4`
- **Signature**: `def list_vehicles_in_fleet(x_amz_target: XAmzTargetListVehiclesInFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListVehiclesInFleetErrorBody]`
- **Error**: `ListVehiclesInFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListVehiclesInFleetOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_list_vehicles_in_fleet.py` |
| `ListVehiclesInFleetErrorBody` | `amazon_iot_fleetwise/errors/list_vehicles_in_fleet_error.py` |

### client.aws_iot_fleetwise.put_logging_options

- **Route**: `POST /#PutLoggingOptions`
- **Auth**: `sigv4`
- **Signature**: `def put_logging_options(x_amz_target: XAmzTargetPutLoggingOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutLoggingOptionsErrorBody]`
- **Error**: `PutLoggingOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutLoggingOptionsOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_put_logging_options.py` |
| `PutLoggingOptionsErrorBody` | `amazon_iot_fleetwise/errors/put_logging_options_error.py` |

### client.aws_iot_fleetwise.register_account

- **Route**: `POST /#RegisterAccount`
- **Auth**: `sigv4`
- **Signature**: `def register_account(x_amz_target: XAmzTargetRegisterAccountOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterAccountErrorBody]`
- **Error**: `RegisterAccountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterAccountOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_register_account.py` |
| `RegisterAccountErrorBody` | `amazon_iot_fleetwise/errors/register_account_error.py` |

### client.aws_iot_fleetwise.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_iot_fleetwise/errors/tag_resource_error.py` |

### client.aws_iot_fleetwise.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_iot_fleetwise/errors/untag_resource_error.py` |

### client.aws_iot_fleetwise.update_campaign

- **Route**: `POST /#UpdateCampaign`
- **Auth**: `sigv4`
- **Signature**: `def update_campaign(x_amz_target: XAmzTargetUpdateCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCampaignErrorBody]`
- **Error**: `UpdateCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateCampaignOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_update_campaign.py` |
| `UpdateCampaignErrorBody` | `amazon_iot_fleetwise/errors/update_campaign_error.py` |

### client.aws_iot_fleetwise.update_decoder_manifest

- **Route**: `POST /#UpdateDecoderManifest`
- **Auth**: `sigv4`
- **Signature**: `def update_decoder_manifest(x_amz_target: XAmzTargetUpdateDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDecoderManifestErrorBody]`
- **Error**: `UpdateDecoderManifestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDecoderManifestOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_update_decoder_manifest.py` |
| `UpdateDecoderManifestErrorBody` | `amazon_iot_fleetwise/errors/update_decoder_manifest_error.py` |

### client.aws_iot_fleetwise.update_fleet

- **Route**: `POST /#UpdateFleet`
- **Auth**: `sigv4`
- **Signature**: `def update_fleet(x_amz_target: XAmzTargetUpdateFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFleetErrorBody]`
- **Error**: `UpdateFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFleetOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_update_fleet.py` |
| `UpdateFleetErrorBody` | `amazon_iot_fleetwise/errors/update_fleet_error.py` |

### client.aws_iot_fleetwise.update_model_manifest

- **Route**: `POST /#UpdateModelManifest`
- **Auth**: `sigv4`
- **Signature**: `def update_model_manifest(x_amz_target: XAmzTargetUpdateModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateModelManifestErrorBody]`
- **Error**: `UpdateModelManifestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateModelManifestOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_update_model_manifest.py` |
| `UpdateModelManifestErrorBody` | `amazon_iot_fleetwise/errors/update_model_manifest_error.py` |

### client.aws_iot_fleetwise.update_signal_catalog

- **Route**: `POST /#UpdateSignalCatalog`
- **Auth**: `sigv4`
- **Signature**: `def update_signal_catalog(x_amz_target: XAmzTargetUpdateSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSignalCatalogErrorBody]`
- **Error**: `UpdateSignalCatalogErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateSignalCatalogOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_update_signal_catalog.py` |
| `UpdateSignalCatalogErrorBody` | `amazon_iot_fleetwise/errors/update_signal_catalog_error.py` |

### client.aws_iot_fleetwise.update_vehicle

- **Route**: `POST /#UpdateVehicle`
- **Auth**: `sigv4`
- **Signature**: `def update_vehicle(x_amz_target: XAmzTargetUpdateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateVehicleErrorBody]`
- **Error**: `UpdateVehicleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateVehicleOrStr` | `amazon_iot_fleetwise/models/enums/x_amz_target_update_vehicle.py` |
| `UpdateVehicleErrorBody` | `amazon_iot_fleetwise/errors/update_vehicle_error.py` |

