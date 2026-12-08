# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonIotFleetwiseClient](amazon_iot_fleetwise/client.py)

## AwsIotFleetwise

> Source: [AwsIotFleetwise](amazon_iot_fleetwise/apis/aws_iot_fleetwise.py)

<details>
<summary><code>def associate_vehicle_fleet(x_amz_target: XAmzTargetAssociateVehicleFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds, or associates, a vehicle with a fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.associate_vehicle_fleet(
        XAmzTargetAssociateVehicleFleet.IO_T_AUTOBAHN_CONTROL_PLANE_ASSOCIATE_VEHICLE_FLEET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateVehicleFleetErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.associate_vehicle_fleet(
        XAmzTargetAssociateVehicleFleet.IO_T_AUTOBAHN_CONTROL_PLANE_ASSOCIATE_VEHICLE_FLEET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateVehicleFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateVehicleFleetOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_associate_vehicle_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[AssociateVehicleFleetErrorBody](amazon_iot_fleetwise/errors/associate_vehicle_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_create_vehicle(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a group, or batch, of vehicles. You must specify a decoder manifest and a vehicle model (model manifest) for each vehicle. For more information, see Create multiple vehicles (AWS CLI) in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.batch_create_vehicle(XAmzTarget.IO_T_AUTOBAHN_CONTROL_PLANE_BATCH_CREATE_VEHICLE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchCreateVehicleErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.batch_create_vehicle(
        XAmzTarget.IO_T_AUTOBAHN_CONTROL_PLANE_BATCH_CREATE_VEHICLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchCreateVehicleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_iot_fleetwise/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[BatchCreateVehicleErrorBody](amazon_iot_fleetwise/errors/batch_create_vehicle_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_update_vehicle(x_amz_target: XAmzTargetBatchUpdateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a group, or batch, of vehicles. You must specify a decoder manifest and a vehicle model (model manifest) for each vehicle. For more information, see Update multiple vehicles (AWS CLI) in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.batch_update_vehicle(
        XAmzTargetBatchUpdateVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_BATCH_UPDATE_VEHICLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpdateVehicleErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.batch_update_vehicle(
        XAmzTargetBatchUpdateVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_BATCH_UPDATE_VEHICLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpdateVehicleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchUpdateVehicleOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_batch_update_vehicle.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[BatchUpdateVehicleErrorBody](amazon_iot_fleetwise/errors/batch_update_vehicle_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_campaign(x_amz_target: XAmzTargetCreateCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an orchestration of data collection rules. The Amazon Web Services IoT FleetWise Edge Agent software running in vehicles uses campaigns to decide how to collect and transfer data to the cloud. You create campaigns in the cloud. After you or your team approve campaigns, Amazon Web Services IoT FleetWise automatically deploys them to vehicles. For more information, see Collect and transfer data with campaigns in the Amazon Web Services IoT FleetWise Developer Guide. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.create_campaign(XAmzTargetCreateCampaign.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_CAMPAIGN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCampaignErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.create_campaign(
        XAmzTargetCreateCampaign.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_CAMPAIGN
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCampaignOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_create_campaign.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[CreateCampaignErrorBody](amazon_iot_fleetwise/errors/create_campaign_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_decoder_manifest(x_amz_target: XAmzTargetCreateDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates the decoder manifest associated with a model manifest. To create a decoder manifest, the following must be true: Every signal decoder has a unique name. Each signal decoder is associated with a network interface. Each network interface has a unique ID. The signal decoders are specified in the model manifest.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.create_decoder_manifest(
        XAmzTargetCreateDecoderManifest.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_DECODER_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDecoderManifestErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.create_decoder_manifest(
        XAmzTargetCreateDecoderManifest.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_DECODER_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDecoderManifestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDecoderManifestOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_create_decoder_manifest.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[CreateDecoderManifestErrorBody](amazon_iot_fleetwise/errors/create_decoder_manifest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_fleet(x_amz_target: XAmzTargetCreateFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a fleet that represents a group of vehicles. You must create both a signal catalog and vehicles before you can create a fleet. For more information, see Fleets in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.create_fleet(XAmzTargetCreateFleet.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_FLEET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFleetErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.create_fleet(XAmzTargetCreateFleet.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_FLEET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateFleetOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_create_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[CreateFleetErrorBody](amazon_iot_fleetwise/errors/create_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_model_manifest(x_amz_target: XAmzTargetCreateModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a vehicle model (model manifest) that specifies signals (attributes, branches, sensors, and actuators). For more information, see Vehicle models in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.create_model_manifest(
        XAmzTargetCreateModelManifest.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_MODEL_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateModelManifestErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.create_model_manifest(
        XAmzTargetCreateModelManifest.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_MODEL_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateModelManifestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateModelManifestOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_create_model_manifest.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[CreateModelManifestErrorBody](amazon_iot_fleetwise/errors/create_model_manifest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_signal_catalog(x_amz_target: XAmzTargetCreateSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a collection of standardized signals that can be reused to create vehicle models.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.create_signal_catalog(
        XAmzTargetCreateSignalCatalog.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_SIGNAL_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSignalCatalogErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.create_signal_catalog(
        XAmzTargetCreateSignalCatalog.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_SIGNAL_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSignalCatalogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateSignalCatalogOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_create_signal_catalog.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[CreateSignalCatalogErrorBody](amazon_iot_fleetwise/errors/create_signal_catalog_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_vehicle(x_amz_target: XAmzTargetCreateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a vehicle, which is an instance of a vehicle model (model manifest). Vehicles created from the same vehicle model consist of the same signals inherited from the vehicle model. If you have an existing Amazon Web Services IoT thing, you can use Amazon Web Services IoT FleetWise to create a vehicle and collect data from your thing. For more information, see Create a vehicle (AWS CLI) in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.create_vehicle(XAmzTargetCreateVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_VEHICLE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVehicleErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.create_vehicle(
        XAmzTargetCreateVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_VEHICLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVehicleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateVehicleOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_create_vehicle.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[CreateVehicleErrorBody](amazon_iot_fleetwise/errors/create_vehicle_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_campaign(x_amz_target: XAmzTargetDeleteCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a data collection campaign. Deleting a campaign suspends all data collection and removes it from any vehicles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.delete_campaign(XAmzTargetDeleteCampaign.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_CAMPAIGN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCampaignErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.delete_campaign(
        XAmzTargetDeleteCampaign.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_CAMPAIGN
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCampaignOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_delete_campaign.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[DeleteCampaignErrorBody](amazon_iot_fleetwise/errors/delete_campaign_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_decoder_manifest(x_amz_target: XAmzTargetDeleteDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a decoder manifest. You can't delete a decoder manifest if it has vehicles associated with it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.delete_decoder_manifest(
        XAmzTargetDeleteDecoderManifest.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_DECODER_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDecoderManifestErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.delete_decoder_manifest(
        XAmzTargetDeleteDecoderManifest.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_DECODER_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDecoderManifestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDecoderManifestOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_delete_decoder_manifest.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[DeleteDecoderManifestErrorBody](amazon_iot_fleetwise/errors/delete_decoder_manifest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_fleet(x_amz_target: XAmzTargetDeleteFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a fleet. Before you delete a fleet, all vehicles must be dissociated from the fleet. For more information, see Delete a fleet (AWS CLI) in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.delete_fleet(XAmzTargetDeleteFleet.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_FLEET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFleetErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.delete_fleet(XAmzTargetDeleteFleet.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_FLEET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteFleetOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_delete_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[DeleteFleetErrorBody](amazon_iot_fleetwise/errors/delete_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_model_manifest(x_amz_target: XAmzTargetDeleteModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a vehicle model (model manifest).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.delete_model_manifest(
        XAmzTargetDeleteModelManifest.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_MODEL_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteModelManifestErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.delete_model_manifest(
        XAmzTargetDeleteModelManifest.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_MODEL_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteModelManifestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteModelManifestOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_delete_model_manifest.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[DeleteModelManifestErrorBody](amazon_iot_fleetwise/errors/delete_model_manifest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_signal_catalog(x_amz_target: XAmzTargetDeleteSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a signal catalog.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.delete_signal_catalog(
        XAmzTargetDeleteSignalCatalog.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_SIGNAL_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSignalCatalogErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.delete_signal_catalog(
        XAmzTargetDeleteSignalCatalog.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_SIGNAL_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSignalCatalogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteSignalCatalogOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_delete_signal_catalog.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[DeleteSignalCatalogErrorBody](amazon_iot_fleetwise/errors/delete_signal_catalog_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vehicle(x_amz_target: XAmzTargetDeleteVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a vehicle and removes it from any campaigns.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.delete_vehicle(XAmzTargetDeleteVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_VEHICLE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVehicleErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.delete_vehicle(
        XAmzTargetDeleteVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_VEHICLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVehicleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteVehicleOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_delete_vehicle.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[DeleteVehicleErrorBody](amazon_iot_fleetwise/errors/delete_vehicle_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_vehicle_fleet(x_amz_target: XAmzTargetDisassociateVehicleFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes, or disassociates, a vehicle from a fleet. Disassociating a vehicle from a fleet doesn't delete the vehicle.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.disassociate_vehicle_fleet(
        XAmzTargetDisassociateVehicleFleet.IO_T_AUTOBAHN_CONTROL_PLANE_DISASSOCIATE_VEHICLE_FLEET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateVehicleFleetErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.disassociate_vehicle_fleet(
        XAmzTargetDisassociateVehicleFleet.IO_T_AUTOBAHN_CONTROL_PLANE_DISASSOCIATE_VEHICLE_FLEET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateVehicleFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateVehicleFleetOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_disassociate_vehicle_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[DisassociateVehicleFleetErrorBody](amazon_iot_fleetwise/errors/disassociate_vehicle_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_campaign(x_amz_target: XAmzTargetGetCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a campaign. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.get_campaign(XAmzTargetGetCampaign.IO_T_AUTOBAHN_CONTROL_PLANE_GET_CAMPAIGN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCampaignErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.get_campaign(XAmzTargetGetCampaign.IO_T_AUTOBAHN_CONTROL_PLANE_GET_CAMPAIGN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCampaignOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_get_campaign.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetCampaignErrorBody](amazon_iot_fleetwise/errors/get_campaign_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_decoder_manifest(x_amz_target: XAmzTargetGetDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a created decoder manifest.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.get_decoder_manifest(
        XAmzTargetGetDecoderManifest.IO_T_AUTOBAHN_CONTROL_PLANE_GET_DECODER_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDecoderManifestErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.get_decoder_manifest(
        XAmzTargetGetDecoderManifest.IO_T_AUTOBAHN_CONTROL_PLANE_GET_DECODER_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDecoderManifestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDecoderManifestOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_get_decoder_manifest.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetDecoderManifestErrorBody](amazon_iot_fleetwise/errors/get_decoder_manifest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_fleet(x_amz_target: XAmzTargetGetFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.get_fleet(XAmzTargetGetFleet.IO_T_AUTOBAHN_CONTROL_PLANE_GET_FLEET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFleetErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.get_fleet(XAmzTargetGetFleet.IO_T_AUTOBAHN_CONTROL_PLANE_GET_FLEET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetFleetOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_get_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetFleetErrorBody](amazon_iot_fleetwise/errors/get_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_logging_options(x_amz_target: XAmzTargetGetLoggingOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the logging options.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.get_logging_options(
        XAmzTargetGetLoggingOptions.IO_T_AUTOBAHN_CONTROL_PLANE_GET_LOGGING_OPTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoggingOptionsErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.get_logging_options(
        XAmzTargetGetLoggingOptions.IO_T_AUTOBAHN_CONTROL_PLANE_GET_LOGGING_OPTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoggingOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLoggingOptionsOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_get_logging_options.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetLoggingOptionsErrorBody](amazon_iot_fleetwise/errors/get_logging_options_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_model_manifest(x_amz_target: XAmzTargetGetModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a vehicle model (model manifest).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.get_model_manifest(
        XAmzTargetGetModelManifest.IO_T_AUTOBAHN_CONTROL_PLANE_GET_MODEL_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetModelManifestErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.get_model_manifest(
        XAmzTargetGetModelManifest.IO_T_AUTOBAHN_CONTROL_PLANE_GET_MODEL_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetModelManifestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetModelManifestOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_get_model_manifest.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetModelManifestErrorBody](amazon_iot_fleetwise/errors/get_model_manifest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_register_account_status(x_amz_target: XAmzTargetGetRegisterAccountStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the status of registering your Amazon Web Services account, IAM, and Amazon Timestream resources so that Amazon Web Services IoT FleetWise can transfer your vehicle data to the Amazon Web Services Cloud. For more information, including step-by-step procedures, see Setting up Amazon Web Services IoT FleetWise. This API operation doesn't require input parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.get_register_account_status(
        XAmzTargetGetRegisterAccountStatus.IO_T_AUTOBAHN_CONTROL_PLANE_GET_REGISTER_ACCOUNT_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRegisterAccountStatusErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.get_register_account_status(
        XAmzTargetGetRegisterAccountStatus.IO_T_AUTOBAHN_CONTROL_PLANE_GET_REGISTER_ACCOUNT_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRegisterAccountStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRegisterAccountStatusOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_get_register_account_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetRegisterAccountStatusErrorBody](amazon_iot_fleetwise/errors/get_register_account_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_signal_catalog(x_amz_target: XAmzTargetGetSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a signal catalog.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.get_signal_catalog(
        XAmzTargetGetSignalCatalog.IO_T_AUTOBAHN_CONTROL_PLANE_GET_SIGNAL_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSignalCatalogErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.get_signal_catalog(
        XAmzTargetGetSignalCatalog.IO_T_AUTOBAHN_CONTROL_PLANE_GET_SIGNAL_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSignalCatalogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSignalCatalogOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_get_signal_catalog.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetSignalCatalogErrorBody](amazon_iot_fleetwise/errors/get_signal_catalog_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vehicle(x_amz_target: XAmzTargetGetVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a vehicle.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.get_vehicle(XAmzTargetGetVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_GET_VEHICLE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVehicleErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.get_vehicle(XAmzTargetGetVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_GET_VEHICLE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVehicleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetVehicleOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_get_vehicle.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetVehicleErrorBody](amazon_iot_fleetwise/errors/get_vehicle_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vehicle_status(x_amz_target: XAmzTargetGetVehicleStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the status of campaigns, decoder manifests, or state templates associated with a vehicle.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.get_vehicle_status(
        XAmzTargetGetVehicleStatus.IO_T_AUTOBAHN_CONTROL_PLANE_GET_VEHICLE_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVehicleStatusErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.get_vehicle_status(
        XAmzTargetGetVehicleStatus.IO_T_AUTOBAHN_CONTROL_PLANE_GET_VEHICLE_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVehicleStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetVehicleStatusOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_get_vehicle_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetVehicleStatusErrorBody](amazon_iot_fleetwise/errors/get_vehicle_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_decoder_manifest(x_amz_target: XAmzTargetImportDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a decoder manifest using your existing CAN DBC file from your local device. The CAN signal name must be unique and not repeated across CAN message definitions in a .dbc file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.import_decoder_manifest(
        XAmzTargetImportDecoderManifest.IO_T_AUTOBAHN_CONTROL_PLANE_IMPORT_DECODER_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportDecoderManifestErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.import_decoder_manifest(
        XAmzTargetImportDecoderManifest.IO_T_AUTOBAHN_CONTROL_PLANE_IMPORT_DECODER_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportDecoderManifestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetImportDecoderManifestOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_import_decoder_manifest.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ImportDecoderManifestErrorBody](amazon_iot_fleetwise/errors/import_decoder_manifest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_signal_catalog(x_amz_target: XAmzTargetImportSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a signal catalog using your existing VSS formatted content from your local device.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.import_signal_catalog(
        XAmzTargetImportSignalCatalog.IO_T_AUTOBAHN_CONTROL_PLANE_IMPORT_SIGNAL_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportSignalCatalogErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.import_signal_catalog(
        XAmzTargetImportSignalCatalog.IO_T_AUTOBAHN_CONTROL_PLANE_IMPORT_SIGNAL_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportSignalCatalogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetImportSignalCatalogOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_import_signal_catalog.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ImportSignalCatalogErrorBody](amazon_iot_fleetwise/errors/import_signal_catalog_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_campaigns(x_amz_target: XAmzTargetListCampaignsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about created campaigns. This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_campaigns(XAmzTargetListCampaigns.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_CAMPAIGNS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCampaignsErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_campaigns(
        XAmzTargetListCampaigns.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_CAMPAIGNS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCampaignsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCampaignsOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_campaigns.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListCampaignsErrorBody](amazon_iot_fleetwise/errors/list_campaigns_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_decoder_manifest_network_interfaces(x_amz_target: XAmzTargetListDecoderManifestNetworkInterfacesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the network interfaces specified in a decoder manifest. This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_decoder_manifest_network_interfaces(
        XAmzTargetListDecoderManifestNetworkInterfaces.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_DECODER_MANIFEST_NETWORK_INTERFACES,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDecoderManifestNetworkInterfacesErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_decoder_manifest_network_interfaces(
        XAmzTargetListDecoderManifestNetworkInterfaces.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_DECODER_MANIFEST_NETWORK_INTERFACES,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDecoderManifestNetworkInterfacesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDecoderManifestNetworkInterfacesOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_decoder_manifest_network_interfaces.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListDecoderManifestNetworkInterfacesErrorBody](amazon_iot_fleetwise/errors/list_decoder_manifest_network_interfaces_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_decoder_manifest_signals(x_amz_target: XAmzTargetListDecoderManifestSignalsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A list of information about signal decoders specified in a decoder manifest. This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_decoder_manifest_signals(
        XAmzTargetListDecoderManifestSignals.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_DECODER_MANIFEST_SIGNALS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDecoderManifestSignalsErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_decoder_manifest_signals(
        XAmzTargetListDecoderManifestSignals.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_DECODER_MANIFEST_SIGNALS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDecoderManifestSignalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDecoderManifestSignalsOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_decoder_manifest_signals.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListDecoderManifestSignalsErrorBody](amazon_iot_fleetwise/errors/list_decoder_manifest_signals_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_decoder_manifests(x_amz_target: XAmzTargetListDecoderManifestsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists decoder manifests. This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_decoder_manifests(
        XAmzTargetListDecoderManifests.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_DECODER_MANIFESTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDecoderManifestsErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_decoder_manifests(
        XAmzTargetListDecoderManifests.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_DECODER_MANIFESTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDecoderManifestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDecoderManifestsOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_decoder_manifests.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListDecoderManifestsErrorBody](amazon_iot_fleetwise/errors/list_decoder_manifests_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_fleets(x_amz_target: XAmzTargetListFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information for each created fleet in an Amazon Web Services account. This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_fleets(XAmzTargetListFleets.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_FLEETS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFleetsErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_fleets(XAmzTargetListFleets.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_FLEETS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFleetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFleetsOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_fleets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListFleetsErrorBody](amazon_iot_fleetwise/errors/list_fleets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_fleets_for_vehicle(x_amz_target: XAmzTargetListFleetsForVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of IDs for all fleets that the vehicle is associated with. This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_fleets_for_vehicle(
        XAmzTargetListFleetsForVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_FLEETS_FOR_VEHICLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFleetsForVehicleErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_fleets_for_vehicle(
        XAmzTargetListFleetsForVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_FLEETS_FOR_VEHICLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFleetsForVehicleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFleetsForVehicleOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_fleets_for_vehicle.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListFleetsForVehicleErrorBody](amazon_iot_fleetwise/errors/list_fleets_for_vehicle_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_model_manifest_nodes(x_amz_target: XAmzTargetListModelManifestNodesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about nodes specified in a vehicle model (model manifest). This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_model_manifest_nodes(
        XAmzTargetListModelManifestNodes.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_MODEL_MANIFEST_NODES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListModelManifestNodesErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_model_manifest_nodes(
        XAmzTargetListModelManifestNodes.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_MODEL_MANIFEST_NODES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListModelManifestNodesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListModelManifestNodesOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_model_manifest_nodes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListModelManifestNodesErrorBody](amazon_iot_fleetwise/errors/list_model_manifest_nodes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_model_manifests(x_amz_target: XAmzTargetListModelManifestsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of vehicle models (model manifests). This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_model_manifests(
        XAmzTargetListModelManifests.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_MODEL_MANIFESTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListModelManifestsErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_model_manifests(
        XAmzTargetListModelManifests.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_MODEL_MANIFESTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListModelManifestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListModelManifestsOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_model_manifests.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListModelManifestsErrorBody](amazon_iot_fleetwise/errors/list_model_manifests_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_signal_catalog_nodes(x_amz_target: XAmzTargetListSignalCatalogNodesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists of information about the signals (nodes) specified in a signal catalog. This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_signal_catalog_nodes(
        XAmzTargetListSignalCatalogNodes.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_SIGNAL_CATALOG_NODES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSignalCatalogNodesErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_signal_catalog_nodes(
        XAmzTargetListSignalCatalogNodes.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_SIGNAL_CATALOG_NODES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSignalCatalogNodesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSignalCatalogNodesOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_signal_catalog_nodes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListSignalCatalogNodesErrorBody](amazon_iot_fleetwise/errors/list_signal_catalog_nodes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_signal_catalogs(x_amz_target: XAmzTargetListSignalCatalogsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the created signal catalogs in an Amazon Web Services account. You can use to list information about each signal (node) specified in a signal catalog. This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_signal_catalogs(
        XAmzTargetListSignalCatalogs.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_SIGNAL_CATALOGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSignalCatalogsErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_signal_catalogs(
        XAmzTargetListSignalCatalogs.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_SIGNAL_CATALOGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSignalCatalogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSignalCatalogsOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_signal_catalogs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListSignalCatalogsErrorBody](amazon_iot_fleetwise/errors/list_signal_catalogs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags (metadata) you have assigned to the resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_tags_for_resource(
        XAmzTargetListTagsForResource.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_tags_for_resource(
        XAmzTargetListTagsForResource.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_iot_fleetwise/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vehicles(x_amz_target: XAmzTargetListVehiclesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of summaries of created vehicles. This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_vehicles(XAmzTargetListVehicles.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_VEHICLES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVehiclesErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_vehicles(XAmzTargetListVehicles.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_VEHICLES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVehiclesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListVehiclesOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_vehicles.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListVehiclesErrorBody](amazon_iot_fleetwise/errors/list_vehicles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vehicles_in_fleet(x_amz_target: XAmzTargetListVehiclesInFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of summaries of all vehicles associated with a fleet. This API operation uses pagination. Specify the nextToken parameter in the request to return more results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.list_vehicles_in_fleet(
        XAmzTargetListVehiclesInFleet.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_VEHICLES_IN_FLEET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVehiclesInFleetErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.list_vehicles_in_fleet(
        XAmzTargetListVehiclesInFleet.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_VEHICLES_IN_FLEET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVehiclesInFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListVehiclesInFleetOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_vehicles_in_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListVehiclesInFleetErrorBody](amazon_iot_fleetwise/errors/list_vehicles_in_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_logging_options(x_amz_target: XAmzTargetPutLoggingOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the logging option.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.put_logging_options(
        XAmzTargetPutLoggingOptions.IO_T_AUTOBAHN_CONTROL_PLANE_PUT_LOGGING_OPTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutLoggingOptionsErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.put_logging_options(
        XAmzTargetPutLoggingOptions.IO_T_AUTOBAHN_CONTROL_PLANE_PUT_LOGGING_OPTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutLoggingOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutLoggingOptionsOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_put_logging_options.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[PutLoggingOptionsErrorBody](amazon_iot_fleetwise/errors/put_logging_options_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_account(x_amz_target: XAmzTargetRegisterAccountOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API operation contains deprecated parameters. Register your account again without the Timestream resources parameter so that Amazon Web Services IoT FleetWise can remove the Timestream metadata stored. You should then pass the data destination into the CreateCampaign API operation. You must delete any existing campaigns that include an empty data destination before you register your account again. For more information, see the DeleteCampaign API operation. If you want to delete the Timestream inline policy from the service-linked role, such as to mitigate an overly permissive policy, you must first delete any existing campaigns. Then delete the service-linked role and register your account again to enable CloudWatch metrics. For more information, see DeleteServiceLinkedRole in the Identity and Access Management API Reference. Registers your Amazon Web Services account, IAM, and Amazon Timestream resources so Amazon Web Services IoT FleetWise can transfer your vehicle data to the Amazon Web Services Cloud. For more information, including step-by-step procedures, see Setting up Amazon Web Services IoT FleetWise. An Amazon Web Services account is not the same thing as a "user." A

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.register_account(XAmzTargetRegisterAccount.IO_T_AUTOBAHN_CONTROL_PLANE_REGISTER_ACCOUNT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterAccountErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.register_account(
        XAmzTargetRegisterAccount.IO_T_AUTOBAHN_CONTROL_PLANE_REGISTER_ACCOUNT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterAccountOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_register_account.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[RegisterAccountErrorBody](amazon_iot_fleetwise/errors/register_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds to or modifies the tags of the given resource. Tags are metadata which can be used to manage a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.tag_resource(XAmzTargetTagResource.IO_T_AUTOBAHN_CONTROL_PLANE_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.tag_resource(XAmzTargetTagResource.IO_T_AUTOBAHN_CONTROL_PLANE_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_iot_fleetwise/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the given tags (metadata) from the resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.untag_resource(XAmzTargetUntagResource.IO_T_AUTOBAHN_CONTROL_PLANE_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.untag_resource(
        XAmzTargetUntagResource.IO_T_AUTOBAHN_CONTROL_PLANE_UNTAG_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_iot_fleetwise/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_campaign(x_amz_target: XAmzTargetUpdateCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a campaign.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.update_campaign(XAmzTargetUpdateCampaign.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_CAMPAIGN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCampaignErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.update_campaign(
        XAmzTargetUpdateCampaign.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_CAMPAIGN
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCampaignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateCampaignOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_update_campaign.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[UpdateCampaignErrorBody](amazon_iot_fleetwise/errors/update_campaign_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_decoder_manifest(x_amz_target: XAmzTargetUpdateDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a decoder manifest. A decoder manifest can only be updated when the status is DRAFT. Only ACTIVE decoder manifests can be associated with vehicles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.update_decoder_manifest(
        XAmzTargetUpdateDecoderManifest.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_DECODER_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDecoderManifestErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.update_decoder_manifest(
        XAmzTargetUpdateDecoderManifest.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_DECODER_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDecoderManifestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDecoderManifestOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_update_decoder_manifest.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[UpdateDecoderManifestErrorBody](amazon_iot_fleetwise/errors/update_decoder_manifest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_fleet(x_amz_target: XAmzTargetUpdateFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the description of an existing fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.update_fleet(XAmzTargetUpdateFleet.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_FLEET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFleetErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.update_fleet(XAmzTargetUpdateFleet.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_FLEET)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFleetOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_update_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[UpdateFleetErrorBody](amazon_iot_fleetwise/errors/update_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_model_manifest(x_amz_target: XAmzTargetUpdateModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a vehicle model (model manifest). If created vehicles are associated with a vehicle model, it can't be updated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.update_model_manifest(
        XAmzTargetUpdateModelManifest.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_MODEL_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateModelManifestErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.update_model_manifest(
        XAmzTargetUpdateModelManifest.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_MODEL_MANIFEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateModelManifestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateModelManifestOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_update_model_manifest.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[UpdateModelManifestErrorBody](amazon_iot_fleetwise/errors/update_model_manifest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_signal_catalog(x_amz_target: XAmzTargetUpdateSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a signal catalog.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.update_signal_catalog(
        XAmzTargetUpdateSignalCatalog.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_SIGNAL_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSignalCatalogErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.update_signal_catalog(
        XAmzTargetUpdateSignalCatalog.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_SIGNAL_CATALOG
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSignalCatalogErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateSignalCatalogOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_update_signal_catalog.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[UpdateSignalCatalogErrorBody](amazon_iot_fleetwise/errors/update_signal_catalog_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_vehicle(x_amz_target: XAmzTargetUpdateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a vehicle. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_iot_fleetwise.update_vehicle(XAmzTargetUpdateVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_VEHICLE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVehicleErrorBody
```

**Async**

```python
try:
    await async_client.aws_iot_fleetwise.update_vehicle(
        XAmzTargetUpdateVehicle.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_VEHICLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVehicleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateVehicleOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_update_vehicle.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[UpdateVehicleErrorBody](amazon_iot_fleetwise/errors/update_vehicle_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_iot_fleetwise/apis/operations.py)

<details>
<summary><code>def get_encryption_configuration(x_amz_target: XAmzTargetAwsIoTFleetWiseOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the encryption configuration for resources and data in Amazon Web Services IoT FleetWise.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_encryption_configuration(
        XAmzTargetAwsIoTFleetWiseOperationsApi.IO_T_AUTOBAHN_CONTROL_PLANE_GET_ENCRYPTION_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEncryptionConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_encryption_configuration(
        XAmzTargetAwsIoTFleetWiseOperationsApi.IO_T_AUTOBAHN_CONTROL_PLANE_GET_ENCRYPTION_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEncryptionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsIoTFleetWiseOperationsApiOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_aws_io_t_fleet_wise_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetEncryptionConfigurationErrorBody](amazon_iot_fleetwise/errors/get_encryption_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_encryption_configuration(x_amz_target: XAmzTargetPutEncryptionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the encryption configuration. Amazon Web Services IoT FleetWise can encrypt your data and resources using an Amazon Web Services managed key. Or, you can use a KMS key that you own and manage. For more information, see Data encryption in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.put_encryption_configuration(
        XAmzTargetPutEncryptionConfiguration.IO_T_AUTOBAHN_CONTROL_PLANE_PUT_ENCRYPTION_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutEncryptionConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.put_encryption_configuration(
        XAmzTargetPutEncryptionConfiguration.IO_T_AUTOBAHN_CONTROL_PLANE_PUT_ENCRYPTION_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutEncryptionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutEncryptionConfigurationOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_put_encryption_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[PutEncryptionConfigurationErrorBody](amazon_iot_fleetwise/errors/put_encryption_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StateTemplate

> Source: [StateTemplate](amazon_iot_fleetwise/apis/state_template.py)

<details>
<summary><code>def create_state_template(x_amz_target: XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a state template. State templates contain state properties, which are signals that belong to a signal catalog that is synchronized between the Amazon Web Services IoT FleetWise Edge and the Amazon Web Services Cloud. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.state_template.create_state_template(
        XAmzTargetAwsIoTFleetWiseStateTemplateApi.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_STATE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStateTemplateErrorBody
```

**Async**

```python
try:
    await async_client.state_template.create_state_template(
        XAmzTargetAwsIoTFleetWiseStateTemplateApi.IO_T_AUTOBAHN_CONTROL_PLANE_CREATE_STATE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStateTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_aws_io_t_fleet_wise_state_template_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[CreateStateTemplateErrorBody](amazon_iot_fleetwise/errors/create_state_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_state_template(x_amz_target: XAmzTargetDeleteStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a state template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.state_template.delete_state_template(
        XAmzTargetDeleteStateTemplate.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_STATE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStateTemplateErrorBody
```

**Async**

```python
try:
    await async_client.state_template.delete_state_template(
        XAmzTargetDeleteStateTemplate.IO_T_AUTOBAHN_CONTROL_PLANE_DELETE_STATE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStateTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteStateTemplateOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_delete_state_template.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[DeleteStateTemplateErrorBody](amazon_iot_fleetwise/errors/delete_state_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_state_template(x_amz_target: XAmzTargetGetStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a state template. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.state_template.get_state_template(XAmzTargetGetStateTemplate.IO_T_AUTOBAHN_CONTROL_PLANE_GET_STATE_TEMPLATE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStateTemplateErrorBody
```

**Async**

```python
try:
    await async_client.state_template.get_state_template(
        XAmzTargetGetStateTemplate.IO_T_AUTOBAHN_CONTROL_PLANE_GET_STATE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStateTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetStateTemplateOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_get_state_template.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[GetStateTemplateErrorBody](amazon_iot_fleetwise/errors/get_state_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_state_templates(x_amz_target: XAmzTargetListStateTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about created state templates. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.state_template.list_state_templates(
        XAmzTargetListStateTemplates.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_STATE_TEMPLATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStateTemplatesErrorBody
```

**Async**

```python
try:
    await async_client.state_template.list_state_templates(
        XAmzTargetListStateTemplates.IO_T_AUTOBAHN_CONTROL_PLANE_LIST_STATE_TEMPLATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStateTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListStateTemplatesOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_list_state_templates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[ListStateTemplatesErrorBody](amazon_iot_fleetwise/errors/list_state_templates_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_state_template(x_amz_target: XAmzTargetUpdateStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a state template. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.state_template.update_state_template(
        XAmzTargetUpdateStateTemplate.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_STATE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStateTemplateErrorBody
```

**Async**

```python
try:
    await async_client.state_template.update_state_template(
        XAmzTargetUpdateStateTemplate.IO_T_AUTOBAHN_CONTROL_PLANE_UPDATE_STATE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStateTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateStateTemplateOrStr](amazon_iot_fleetwise/models/enums/x_amz_target_update_state_template.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_fleetwise/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iot_fleetwise/core/exceptions.py)&#91;[UpdateStateTemplateErrorBody](amazon_iot_fleetwise/errors/update_state_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_fleetwise/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

