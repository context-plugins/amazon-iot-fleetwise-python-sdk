from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.associate_vehicle_fleet_error import AssociateVehicleFleetErrorBody, associate_vehicle_fleet_error_mapper
from ..errors.batch_create_vehicle_error import BatchCreateVehicleErrorBody, batch_create_vehicle_error_mapper
from ..errors.batch_update_vehicle_error import BatchUpdateVehicleErrorBody, batch_update_vehicle_error_mapper
from ..errors.create_campaign_error import CreateCampaignErrorBody, create_campaign_error_mapper
from ..errors.create_decoder_manifest_error import CreateDecoderManifestErrorBody, create_decoder_manifest_error_mapper
from ..errors.create_fleet_error import CreateFleetErrorBody, create_fleet_error_mapper
from ..errors.create_model_manifest_error import CreateModelManifestErrorBody, create_model_manifest_error_mapper
from ..errors.create_signal_catalog_error import CreateSignalCatalogErrorBody, create_signal_catalog_error_mapper
from ..errors.create_vehicle_error import CreateVehicleErrorBody, create_vehicle_error_mapper
from ..errors.delete_campaign_error import DeleteCampaignErrorBody, delete_campaign_error_mapper
from ..errors.delete_decoder_manifest_error import DeleteDecoderManifestErrorBody, delete_decoder_manifest_error_mapper
from ..errors.delete_fleet_error import DeleteFleetErrorBody, delete_fleet_error_mapper
from ..errors.delete_model_manifest_error import DeleteModelManifestErrorBody, delete_model_manifest_error_mapper
from ..errors.delete_signal_catalog_error import DeleteSignalCatalogErrorBody, delete_signal_catalog_error_mapper
from ..errors.delete_vehicle_error import DeleteVehicleErrorBody, delete_vehicle_error_mapper
from ..errors.disassociate_vehicle_fleet_error import (
    DisassociateVehicleFleetErrorBody,
    disassociate_vehicle_fleet_error_mapper,
)
from ..errors.get_campaign_error import GetCampaignErrorBody, get_campaign_error_mapper
from ..errors.get_decoder_manifest_error import GetDecoderManifestErrorBody, get_decoder_manifest_error_mapper
from ..errors.get_fleet_error import GetFleetErrorBody, get_fleet_error_mapper
from ..errors.get_logging_options_error import GetLoggingOptionsErrorBody, get_logging_options_error_mapper
from ..errors.get_model_manifest_error import GetModelManifestErrorBody, get_model_manifest_error_mapper
from ..errors.get_register_account_status_error import (
    GetRegisterAccountStatusErrorBody,
    get_register_account_status_error_mapper,
)
from ..errors.get_signal_catalog_error import GetSignalCatalogErrorBody, get_signal_catalog_error_mapper
from ..errors.get_vehicle_error import GetVehicleErrorBody, get_vehicle_error_mapper
from ..errors.get_vehicle_status_error import GetVehicleStatusErrorBody, get_vehicle_status_error_mapper
from ..errors.import_decoder_manifest_error import ImportDecoderManifestErrorBody, import_decoder_manifest_error_mapper
from ..errors.import_signal_catalog_error import ImportSignalCatalogErrorBody, import_signal_catalog_error_mapper
from ..errors.list_campaigns_error import ListCampaignsErrorBody, list_campaigns_error_mapper
from ..errors.list_decoder_manifest_network_interfaces_error import (
    ListDecoderManifestNetworkInterfacesErrorBody,
    list_decoder_manifest_network_interfaces_error_mapper,
)
from ..errors.list_decoder_manifest_signals_error import (
    ListDecoderManifestSignalsErrorBody,
    list_decoder_manifest_signals_error_mapper,
)
from ..errors.list_decoder_manifests_error import ListDecoderManifestsErrorBody, list_decoder_manifests_error_mapper
from ..errors.list_fleets_error import ListFleetsErrorBody, list_fleets_error_mapper
from ..errors.list_fleets_for_vehicle_error import ListFleetsForVehicleErrorBody, list_fleets_for_vehicle_error_mapper
from ..errors.list_model_manifest_nodes_error import (
    ListModelManifestNodesErrorBody,
    list_model_manifest_nodes_error_mapper,
)
from ..errors.list_model_manifests_error import ListModelManifestsErrorBody, list_model_manifests_error_mapper
from ..errors.list_signal_catalog_nodes_error import (
    ListSignalCatalogNodesErrorBody,
    list_signal_catalog_nodes_error_mapper,
)
from ..errors.list_signal_catalogs_error import ListSignalCatalogsErrorBody, list_signal_catalogs_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.list_vehicles_error import ListVehiclesErrorBody, list_vehicles_error_mapper
from ..errors.list_vehicles_in_fleet_error import ListVehiclesInFleetErrorBody, list_vehicles_in_fleet_error_mapper
from ..errors.put_logging_options_error import PutLoggingOptionsErrorBody, put_logging_options_error_mapper
from ..errors.register_account_error import RegisterAccountErrorBody, register_account_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_campaign_error import UpdateCampaignErrorBody, update_campaign_error_mapper
from ..errors.update_decoder_manifest_error import UpdateDecoderManifestErrorBody, update_decoder_manifest_error_mapper
from ..errors.update_fleet_error import UpdateFleetErrorBody, update_fleet_error_mapper
from ..errors.update_model_manifest_error import UpdateModelManifestErrorBody, update_model_manifest_error_mapper
from ..errors.update_signal_catalog_error import UpdateSignalCatalogErrorBody, update_signal_catalog_error_mapper
from ..errors.update_vehicle_error import UpdateVehicleErrorBody, update_vehicle_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_associate_vehicle_fleet import XAmzTargetAssociateVehicleFleetOrStr
from ..models.enums.x_amz_target_batch_update_vehicle import XAmzTargetBatchUpdateVehicleOrStr
from ..models.enums.x_amz_target_create_campaign import XAmzTargetCreateCampaignOrStr
from ..models.enums.x_amz_target_create_decoder_manifest import XAmzTargetCreateDecoderManifestOrStr
from ..models.enums.x_amz_target_create_fleet import XAmzTargetCreateFleetOrStr
from ..models.enums.x_amz_target_create_model_manifest import XAmzTargetCreateModelManifestOrStr
from ..models.enums.x_amz_target_create_signal_catalog import XAmzTargetCreateSignalCatalogOrStr
from ..models.enums.x_amz_target_create_vehicle import XAmzTargetCreateVehicleOrStr
from ..models.enums.x_amz_target_delete_campaign import XAmzTargetDeleteCampaignOrStr
from ..models.enums.x_amz_target_delete_decoder_manifest import XAmzTargetDeleteDecoderManifestOrStr
from ..models.enums.x_amz_target_delete_fleet import XAmzTargetDeleteFleetOrStr
from ..models.enums.x_amz_target_delete_model_manifest import XAmzTargetDeleteModelManifestOrStr
from ..models.enums.x_amz_target_delete_signal_catalog import XAmzTargetDeleteSignalCatalogOrStr
from ..models.enums.x_amz_target_delete_vehicle import XAmzTargetDeleteVehicleOrStr
from ..models.enums.x_amz_target_disassociate_vehicle_fleet import XAmzTargetDisassociateVehicleFleetOrStr
from ..models.enums.x_amz_target_get_campaign import XAmzTargetGetCampaignOrStr
from ..models.enums.x_amz_target_get_decoder_manifest import XAmzTargetGetDecoderManifestOrStr
from ..models.enums.x_amz_target_get_fleet import XAmzTargetGetFleetOrStr
from ..models.enums.x_amz_target_get_logging_options import XAmzTargetGetLoggingOptionsOrStr
from ..models.enums.x_amz_target_get_model_manifest import XAmzTargetGetModelManifestOrStr
from ..models.enums.x_amz_target_get_register_account_status import XAmzTargetGetRegisterAccountStatusOrStr
from ..models.enums.x_amz_target_get_signal_catalog import XAmzTargetGetSignalCatalogOrStr
from ..models.enums.x_amz_target_get_vehicle import XAmzTargetGetVehicleOrStr
from ..models.enums.x_amz_target_get_vehicle_status import XAmzTargetGetVehicleStatusOrStr
from ..models.enums.x_amz_target_import_decoder_manifest import XAmzTargetImportDecoderManifestOrStr
from ..models.enums.x_amz_target_import_signal_catalog import XAmzTargetImportSignalCatalogOrStr
from ..models.enums.x_amz_target_list_campaigns import XAmzTargetListCampaignsOrStr
from ..models.enums.x_amz_target_list_decoder_manifest_network_interfaces import (
    XAmzTargetListDecoderManifestNetworkInterfacesOrStr,
)
from ..models.enums.x_amz_target_list_decoder_manifest_signals import XAmzTargetListDecoderManifestSignalsOrStr
from ..models.enums.x_amz_target_list_decoder_manifests import XAmzTargetListDecoderManifestsOrStr
from ..models.enums.x_amz_target_list_fleets import XAmzTargetListFleetsOrStr
from ..models.enums.x_amz_target_list_fleets_for_vehicle import XAmzTargetListFleetsForVehicleOrStr
from ..models.enums.x_amz_target_list_model_manifest_nodes import XAmzTargetListModelManifestNodesOrStr
from ..models.enums.x_amz_target_list_model_manifests import XAmzTargetListModelManifestsOrStr
from ..models.enums.x_amz_target_list_signal_catalog_nodes import XAmzTargetListSignalCatalogNodesOrStr
from ..models.enums.x_amz_target_list_signal_catalogs import XAmzTargetListSignalCatalogsOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_list_vehicles import XAmzTargetListVehiclesOrStr
from ..models.enums.x_amz_target_list_vehicles_in_fleet import XAmzTargetListVehiclesInFleetOrStr
from ..models.enums.x_amz_target_put_logging_options import XAmzTargetPutLoggingOptionsOrStr
from ..models.enums.x_amz_target_register_account import XAmzTargetRegisterAccountOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_campaign import XAmzTargetUpdateCampaignOrStr
from ..models.enums.x_amz_target_update_decoder_manifest import XAmzTargetUpdateDecoderManifestOrStr
from ..models.enums.x_amz_target_update_fleet import XAmzTargetUpdateFleetOrStr
from ..models.enums.x_amz_target_update_model_manifest import XAmzTargetUpdateModelManifestOrStr
from ..models.enums.x_amz_target_update_signal_catalog import XAmzTargetUpdateSignalCatalogOrStr
from ..models.enums.x_amz_target_update_vehicle import XAmzTargetUpdateVehicleOrStr
from ..server.server import Server


class AwsIotFleetwise:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsIotFleetwiseWithRawResponse(client, server, auth)

    def associate_vehicle_fleet(
        self, x_amz_target: XAmzTargetAssociateVehicleFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds, or associates, a vehicle with a fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException LimitExceededException;
                ValidationException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_vehicle_fleet(x_amz_target, request_options=request_options))

    def batch_create_vehicle(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a group, or batch, of vehicles. You must specify a decoder manifest and a vehicle model (model
        manifest) for each vehicle. For more information, see Create multiple vehicles (AWS CLI) in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException LimitExceededException;
                ValidationException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_create_vehicle(x_amz_target, request_options=request_options))

    def batch_update_vehicle(
        self, x_amz_target: XAmzTargetBatchUpdateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a group, or batch, of vehicles. You must specify a decoder manifest and a vehicle model (model
        manifest) for each vehicle. For more information, see Update multiple vehicles (AWS CLI) in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException LimitExceededException;
                ValidationException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_update_vehicle(x_amz_target, request_options=request_options))

    def create_campaign(
        self, x_amz_target: XAmzTargetCreateCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an orchestration of data collection rules. The Amazon Web Services IoT FleetWise Edge Agent software
        running in vehicles uses campaigns to decide how to collect and transfer data to the cloud. You create campaigns
        in the cloud. After you or your team approve campaigns, Amazon Web Services IoT FleetWise automatically deploys
        them to vehicles. For more information, see Collect and transfer data with campaigns in the Amazon Web Services
        IoT FleetWise Developer Guide. Access to certain Amazon Web Services IoT FleetWise features is currently gated.
        For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT
        FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException LimitExceededException; ValidationException
                ResourceNotFoundException ThrottlingException InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_campaign(x_amz_target, request_options=request_options))

    def create_decoder_manifest(
        self, x_amz_target: XAmzTargetCreateDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates the decoder manifest associated with a model manifest. To create a decoder manifest, the following
        must be true: Every signal decoder has a unique name. Each signal decoder is associated with a network
        interface. Each network interface has a unique ID. The signal decoders are specified in the model manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecoderManifestValidationException;
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_decoder_manifest(x_amz_target, request_options=request_options))

    def create_fleet(
        self, x_amz_target: XAmzTargetCreateFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a fleet that represents a group of vehicles. You must create both a signal catalog and vehicles
        before you can create a fleet. For more information, see Fleets in the Amazon Web Services IoT FleetWise
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_fleet(x_amz_target, request_options=request_options))

    def create_model_manifest(
        self, x_amz_target: XAmzTargetCreateModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a vehicle model (model manifest) that specifies signals (attributes, branches, sensors, and
        actuators). For more information, see Vehicle models in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InvalidSignalsException; LimitExceededException;
                ValidationException ResourceNotFoundException ThrottlingException InternalServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_model_manifest(x_amz_target, request_options=request_options))

    def create_signal_catalog(
        self, x_amz_target: XAmzTargetCreateSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a collection of standardized signals that can be reused to create vehicle models.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InvalidNodeException; InvalidSignalsException;
                LimitExceededException; ValidationException ThrottlingException InternalServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_signal_catalog(x_amz_target, request_options=request_options))

    def create_vehicle(
        self, x_amz_target: XAmzTargetCreateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a vehicle, which is an instance of a vehicle model (model manifest). Vehicles created from the same
        vehicle model consist of the same signals inherited from the vehicle model. If you have an existing Amazon Web
        Services IoT thing, you can use Amazon Web Services IoT FleetWise to create a vehicle and collect data from your
        thing. For more information, see Create a vehicle (AWS CLI) in the Amazon Web Services IoT FleetWise Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_vehicle(x_amz_target, request_options=request_options))

    def delete_campaign(
        self, x_amz_target: XAmzTargetDeleteCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a data collection campaign. Deleting a campaign suspends all data collection and removes it from any
        vehicles.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_campaign(x_amz_target, request_options=request_options))

    def delete_decoder_manifest(
        self, x_amz_target: XAmzTargetDeleteDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a decoder manifest. You can't delete a decoder manifest if it has vehicles associated with it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_decoder_manifest(x_amz_target, request_options=request_options))

    def delete_fleet(
        self, x_amz_target: XAmzTargetDeleteFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a fleet. Before you delete a fleet, all vehicles must be dissociated from the fleet. For more
        information, see Delete a fleet (AWS CLI) in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_fleet(x_amz_target, request_options=request_options))

    def delete_model_manifest(
        self, x_amz_target: XAmzTargetDeleteModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a vehicle model (model manifest).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_model_manifest(x_amz_target, request_options=request_options))

    def delete_signal_catalog(
        self, x_amz_target: XAmzTargetDeleteSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_signal_catalog(x_amz_target, request_options=request_options))

    def delete_vehicle(
        self, x_amz_target: XAmzTargetDeleteVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a vehicle and removes it from any campaigns.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_vehicle(x_amz_target, request_options=request_options))

    def disassociate_vehicle_fleet(
        self,
        x_amz_target: XAmzTargetDisassociateVehicleFleetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes, or disassociates, a vehicle from a fleet. Disassociating a vehicle from a fleet doesn't delete the
        vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_vehicle_fleet(x_amz_target, request_options=request_options))

    def get_campaign(
        self, x_amz_target: XAmzTargetGetCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a campaign. Access to certain Amazon Web Services IoT FleetWise features is
        currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_campaign(x_amz_target, request_options=request_options))

    def get_decoder_manifest(
        self, x_amz_target: XAmzTargetGetDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a created decoder manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_decoder_manifest(x_amz_target, request_options=request_options))

    def get_fleet(
        self, x_amz_target: XAmzTargetGetFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_fleet(x_amz_target, request_options=request_options))

    def get_logging_options(
        self, x_amz_target: XAmzTargetGetLoggingOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the logging options.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_logging_options(x_amz_target, request_options=request_options))

    def get_model_manifest(
        self, x_amz_target: XAmzTargetGetModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a vehicle model (model manifest).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_model_manifest(x_amz_target, request_options=request_options))

    def get_register_account_status(
        self,
        x_amz_target: XAmzTargetGetRegisterAccountStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the status of registering your Amazon Web Services account, IAM, and Amazon
        Timestream resources so that Amazon Web Services IoT FleetWise can transfer your vehicle data to the Amazon Web
        Services Cloud. For more information, including step-by-step procedures, see Setting up Amazon Web Services IoT
        FleetWise. This API operation doesn't require input parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_register_account_status(x_amz_target, request_options=request_options)
        )

    def get_signal_catalog(
        self, x_amz_target: XAmzTargetGetSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_signal_catalog(x_amz_target, request_options=request_options))

    def get_vehicle(
        self, x_amz_target: XAmzTargetGetVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_vehicle(x_amz_target, request_options=request_options))

    def get_vehicle_status(
        self, x_amz_target: XAmzTargetGetVehicleStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about the status of campaigns, decoder manifests, or state templates associated with a
        vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_vehicle_status(x_amz_target, request_options=request_options))

    def import_decoder_manifest(
        self, x_amz_target: XAmzTargetImportDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a decoder manifest using your existing CAN DBC file from your local device. The CAN signal name must
        be unique and not repeated across CAN message definitions in a .dbc file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecoderManifestValidationException;
                InvalidSignalsException; ValidationException ResourceNotFoundException ThrottlingException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.import_decoder_manifest(x_amz_target, request_options=request_options))

    def import_signal_catalog(
        self, x_amz_target: XAmzTargetImportSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a signal catalog using your existing VSS formatted content from your local device.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                InvalidSignalsException; LimitExceededException; ValidationException ResourceNotFoundException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.import_signal_catalog(x_amz_target, request_options=request_options))

    def list_campaigns(
        self, x_amz_target: XAmzTargetListCampaignsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists information about created campaigns. This API operation uses pagination. Specify the nextToken
        parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException ValidationException InternalServerException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_campaigns(x_amz_target, request_options=request_options))

    def list_decoder_manifest_network_interfaces(
        self,
        x_amz_target: XAmzTargetListDecoderManifestNetworkInterfacesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the network interfaces specified in a decoder manifest. This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_decoder_manifest_network_interfaces(
                x_amz_target, request_options=request_options
            ),
        )

    def list_decoder_manifest_signals(
        self,
        x_amz_target: XAmzTargetListDecoderManifestSignalsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """A list of information about signal decoders specified in a decoder manifest. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_decoder_manifest_signals(x_amz_target, request_options=request_options)
        )

    def list_decoder_manifests(
        self, x_amz_target: XAmzTargetListDecoderManifestsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists decoder manifests. This API operation uses pagination. Specify the nextToken parameter in the request
        to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_decoder_manifests(x_amz_target, request_options=request_options))

    def list_fleets(
        self, x_amz_target: XAmzTargetListFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information for each created fleet in an Amazon Web Services account. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_fleets(x_amz_target, request_options=request_options))

    def list_fleets_for_vehicle(
        self, x_amz_target: XAmzTargetListFleetsForVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of IDs for all fleets that the vehicle is associated with. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_fleets_for_vehicle(x_amz_target, request_options=request_options))

    def list_model_manifest_nodes(
        self,
        x_amz_target: XAmzTargetListModelManifestNodesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists information about nodes specified in a vehicle model (model manifest). This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException LimitExceededException;
                ValidationException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_model_manifest_nodes(x_amz_target, request_options=request_options))

    def list_model_manifests(
        self, x_amz_target: XAmzTargetListModelManifestsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of vehicle models (model manifests). This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_model_manifests(x_amz_target, request_options=request_options))

    def list_signal_catalog_nodes(
        self,
        x_amz_target: XAmzTargetListSignalCatalogNodesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists of information about the signals (nodes) specified in a signal catalog. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException LimitExceededException;
                ValidationException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_signal_catalog_nodes(x_amz_target, request_options=request_options))

    def list_signal_catalogs(
        self, x_amz_target: XAmzTargetListSignalCatalogsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all the created signal catalogs in an Amazon Web Services account. You can use to list information
        about each signal (node) specified in a signal catalog. This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_signal_catalogs(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the tags (metadata) you have assigned to the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def list_vehicles(
        self, x_amz_target: XAmzTargetListVehiclesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of summaries of created vehicles. This API operation uses pagination. Specify the nextToken
        parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_vehicles(x_amz_target, request_options=request_options))

    def list_vehicles_in_fleet(
        self, x_amz_target: XAmzTargetListVehiclesInFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of summaries of all vehicles associated with a fleet. This API operation uses pagination.
        Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_vehicles_in_fleet(x_amz_target, request_options=request_options))

    def put_logging_options(
        self, x_amz_target: XAmzTargetPutLoggingOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates the logging option.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ThrottlingException
                ValidationException InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_logging_options(x_amz_target, request_options=request_options))

    def register_account(
        self, x_amz_target: XAmzTargetRegisterAccountOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This API operation contains deprecated parameters. Register your account again without the Timestream
        resources parameter so that Amazon Web Services IoT FleetWise can remove the Timestream metadata stored. You
        should then pass the data destination into the CreateCampaign API operation. You must delete any existing
        campaigns that include an empty data destination before you register your account again. For more information,
        see the DeleteCampaign API operation. If you want to delete the Timestream inline policy from the service-linked
        role, such as to mitigate an overly permissive policy, you must first delete any existing campaigns. Then delete
        the service-linked role and register your account again to enable CloudWatch metrics. For more information, see
        DeleteServiceLinkedRole in the Identity and Access Management API Reference. Registers your Amazon Web Services
        account, IAM, and Amazon Timestream resources so Amazon Web Services IoT FleetWise can transfer your vehicle
        data to the Amazon Web Services Cloud. For more information, including step-by-step procedures, see Setting up
        Amazon Web Services IoT FleetWise. An Amazon Web Services account is not the same thing as a "user." A

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.register_account(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds to or modifies the tags of the given resource. Tags are metadata which can be used to manage a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the given tags (metadata) from the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_campaign(
        self, x_amz_target: XAmzTargetUpdateCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a campaign.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ThrottlingException
                ValidationException InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_campaign(x_amz_target, request_options=request_options))

    def update_decoder_manifest(
        self, x_amz_target: XAmzTargetUpdateDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a decoder manifest. A decoder manifest can only be updated when the status is DRAFT. Only ACTIVE
        decoder manifests can be associated with vehicles.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecoderManifestValidationException;
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_decoder_manifest(x_amz_target, request_options=request_options))

    def update_fleet(
        self, x_amz_target: XAmzTargetUpdateFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the description of an existing fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_fleet(x_amz_target, request_options=request_options))

    def update_model_manifest(
        self, x_amz_target: XAmzTargetUpdateModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a vehicle model (model manifest). If created vehicles are associated with a vehicle model, it can't
        be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                InvalidSignalsException; ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_model_manifest(x_amz_target, request_options=request_options))

    def update_signal_catalog(
        self, x_amz_target: XAmzTargetUpdateSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                InvalidNodeException; InvalidSignalsException; LimitExceededException; ValidationException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_signal_catalog(x_amz_target, request_options=request_options))

    def update_vehicle(
        self, x_amz_target: XAmzTargetUpdateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a vehicle. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more
        information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_vehicle(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AwsIotFleetwiseWithRawResponse:
        return self._with_raw_response


class AsyncAwsIotFleetwise:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsIotFleetwiseWithRawResponse(client, server, auth)

    async def associate_vehicle_fleet(
        self,
        x_amz_target: XAmzTargetAssociateVehicleFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds, or associates, a vehicle with a fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException LimitExceededException;
                ValidationException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_vehicle_fleet(x_amz_target, request_options=request_options)
        )

    async def batch_create_vehicle(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a group, or batch, of vehicles. You must specify a decoder manifest and a vehicle model (model
        manifest) for each vehicle. For more information, see Create multiple vehicles (AWS CLI) in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException LimitExceededException;
                ValidationException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.batch_create_vehicle(x_amz_target, request_options=request_options))

    async def batch_update_vehicle(
        self,
        x_amz_target: XAmzTargetBatchUpdateVehicleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a group, or batch, of vehicles. You must specify a decoder manifest and a vehicle model (model
        manifest) for each vehicle. For more information, see Update multiple vehicles (AWS CLI) in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException LimitExceededException;
                ValidationException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.batch_update_vehicle(x_amz_target, request_options=request_options))

    async def create_campaign(
        self, x_amz_target: XAmzTargetCreateCampaignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an orchestration of data collection rules. The Amazon Web Services IoT FleetWise Edge Agent software
        running in vehicles uses campaigns to decide how to collect and transfer data to the cloud. You create campaigns
        in the cloud. After you or your team approve campaigns, Amazon Web Services IoT FleetWise automatically deploys
        them to vehicles. For more information, see Collect and transfer data with campaigns in the Amazon Web Services
        IoT FleetWise Developer Guide. Access to certain Amazon Web Services IoT FleetWise features is currently gated.
        For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT
        FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException LimitExceededException; ValidationException
                ResourceNotFoundException ThrottlingException InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_campaign(x_amz_target, request_options=request_options))

    async def create_decoder_manifest(
        self,
        x_amz_target: XAmzTargetCreateDecoderManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates the decoder manifest associated with a model manifest. To create a decoder manifest, the following
        must be true: Every signal decoder has a unique name. Each signal decoder is associated with a network
        interface. Each network interface has a unique ID. The signal decoders are specified in the model manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecoderManifestValidationException;
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_decoder_manifest(x_amz_target, request_options=request_options)
        )

    async def create_fleet(
        self, x_amz_target: XAmzTargetCreateFleetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a fleet that represents a group of vehicles. You must create both a signal catalog and vehicles
        before you can create a fleet. For more information, see Fleets in the Amazon Web Services IoT FleetWise
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_fleet(x_amz_target, request_options=request_options))

    async def create_model_manifest(
        self,
        x_amz_target: XAmzTargetCreateModelManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a vehicle model (model manifest) that specifies signals (attributes, branches, sensors, and
        actuators). For more information, see Vehicle models in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InvalidSignalsException; LimitExceededException;
                ValidationException ResourceNotFoundException ThrottlingException InternalServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_model_manifest(x_amz_target, request_options=request_options)
        )

    async def create_signal_catalog(
        self,
        x_amz_target: XAmzTargetCreateSignalCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a collection of standardized signals that can be reused to create vehicle models.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InvalidNodeException; InvalidSignalsException;
                LimitExceededException; ValidationException ThrottlingException InternalServerException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_signal_catalog(x_amz_target, request_options=request_options)
        )

    async def create_vehicle(
        self, x_amz_target: XAmzTargetCreateVehicleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a vehicle, which is an instance of a vehicle model (model manifest). Vehicles created from the same
        vehicle model consist of the same signals inherited from the vehicle model. If you have an existing Amazon Web
        Services IoT thing, you can use Amazon Web Services IoT FleetWise to create a vehicle and collect data from your
        thing. For more information, see Create a vehicle (AWS CLI) in the Amazon Web Services IoT FleetWise Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_vehicle(x_amz_target, request_options=request_options))

    async def delete_campaign(
        self, x_amz_target: XAmzTargetDeleteCampaignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a data collection campaign. Deleting a campaign suspends all data collection and removes it from any
        vehicles.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_campaign(x_amz_target, request_options=request_options))

    async def delete_decoder_manifest(
        self,
        x_amz_target: XAmzTargetDeleteDecoderManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a decoder manifest. You can't delete a decoder manifest if it has vehicles associated with it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_decoder_manifest(x_amz_target, request_options=request_options)
        )

    async def delete_fleet(
        self, x_amz_target: XAmzTargetDeleteFleetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a fleet. Before you delete a fleet, all vehicles must be dissociated from the fleet. For more
        information, see Delete a fleet (AWS CLI) in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_fleet(x_amz_target, request_options=request_options))

    async def delete_model_manifest(
        self,
        x_amz_target: XAmzTargetDeleteModelManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a vehicle model (model manifest).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_model_manifest(x_amz_target, request_options=request_options)
        )

    async def delete_signal_catalog(
        self,
        x_amz_target: XAmzTargetDeleteSignalCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_signal_catalog(x_amz_target, request_options=request_options)
        )

    async def delete_vehicle(
        self, x_amz_target: XAmzTargetDeleteVehicleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a vehicle and removes it from any campaigns.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_vehicle(x_amz_target, request_options=request_options))

    async def disassociate_vehicle_fleet(
        self,
        x_amz_target: XAmzTargetDisassociateVehicleFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes, or disassociates, a vehicle from a fleet. Disassociating a vehicle from a fleet doesn't delete the
        vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_vehicle_fleet(x_amz_target, request_options=request_options)
        )

    async def get_campaign(
        self, x_amz_target: XAmzTargetGetCampaignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a campaign. Access to certain Amazon Web Services IoT FleetWise features is
        currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_campaign(x_amz_target, request_options=request_options))

    async def get_decoder_manifest(
        self,
        x_amz_target: XAmzTargetGetDecoderManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about a created decoder manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_decoder_manifest(x_amz_target, request_options=request_options))

    async def get_fleet(
        self, x_amz_target: XAmzTargetGetFleetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_fleet(x_amz_target, request_options=request_options))

    async def get_logging_options(
        self,
        x_amz_target: XAmzTargetGetLoggingOptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the logging options.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_logging_options(x_amz_target, request_options=request_options))

    async def get_model_manifest(
        self, x_amz_target: XAmzTargetGetModelManifestOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a vehicle model (model manifest).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_model_manifest(x_amz_target, request_options=request_options))

    async def get_register_account_status(
        self,
        x_amz_target: XAmzTargetGetRegisterAccountStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the status of registering your Amazon Web Services account, IAM, and Amazon
        Timestream resources so that Amazon Web Services IoT FleetWise can transfer your vehicle data to the Amazon Web
        Services Cloud. For more information, including step-by-step procedures, see Setting up Amazon Web Services IoT
        FleetWise. This API operation doesn't require input parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_register_account_status(x_amz_target, request_options=request_options)
        )

    async def get_signal_catalog(
        self, x_amz_target: XAmzTargetGetSignalCatalogOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_signal_catalog(x_amz_target, request_options=request_options))

    async def get_vehicle(
        self, x_amz_target: XAmzTargetGetVehicleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_vehicle(x_amz_target, request_options=request_options))

    async def get_vehicle_status(
        self, x_amz_target: XAmzTargetGetVehicleStatusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about the status of campaigns, decoder manifests, or state templates associated with a
        vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_vehicle_status(x_amz_target, request_options=request_options))

    async def import_decoder_manifest(
        self,
        x_amz_target: XAmzTargetImportDecoderManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a decoder manifest using your existing CAN DBC file from your local device. The CAN signal name must
        be unique and not repeated across CAN message definitions in a .dbc file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecoderManifestValidationException;
                InvalidSignalsException; ValidationException ResourceNotFoundException ThrottlingException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.import_decoder_manifest(x_amz_target, request_options=request_options)
        )

    async def import_signal_catalog(
        self,
        x_amz_target: XAmzTargetImportSignalCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a signal catalog using your existing VSS formatted content from your local device.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                InvalidSignalsException; LimitExceededException; ValidationException ResourceNotFoundException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.import_signal_catalog(x_amz_target, request_options=request_options)
        )

    async def list_campaigns(
        self, x_amz_target: XAmzTargetListCampaignsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists information about created campaigns. This API operation uses pagination. Specify the nextToken
        parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ThrottlingException ValidationException InternalServerException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_campaigns(x_amz_target, request_options=request_options))

    async def list_decoder_manifest_network_interfaces(
        self,
        x_amz_target: XAmzTargetListDecoderManifestNetworkInterfacesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the network interfaces specified in a decoder manifest. This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_decoder_manifest_network_interfaces(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_decoder_manifest_signals(
        self,
        x_amz_target: XAmzTargetListDecoderManifestSignalsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """A list of information about signal decoders specified in a decoder manifest. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_decoder_manifest_signals(x_amz_target, request_options=request_options)
        )

    async def list_decoder_manifests(
        self,
        x_amz_target: XAmzTargetListDecoderManifestsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists decoder manifests. This API operation uses pagination. Specify the nextToken parameter in the request
        to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_decoder_manifests(x_amz_target, request_options=request_options)
        )

    async def list_fleets(
        self, x_amz_target: XAmzTargetListFleetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information for each created fleet in an Amazon Web Services account. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_fleets(x_amz_target, request_options=request_options))

    async def list_fleets_for_vehicle(
        self,
        x_amz_target: XAmzTargetListFleetsForVehicleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of IDs for all fleets that the vehicle is associated with. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_fleets_for_vehicle(x_amz_target, request_options=request_options)
        )

    async def list_model_manifest_nodes(
        self,
        x_amz_target: XAmzTargetListModelManifestNodesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists information about nodes specified in a vehicle model (model manifest). This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException LimitExceededException;
                ValidationException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_model_manifest_nodes(x_amz_target, request_options=request_options)
        )

    async def list_model_manifests(
        self,
        x_amz_target: XAmzTargetListModelManifestsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of vehicle models (model manifests). This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_model_manifests(x_amz_target, request_options=request_options))

    async def list_signal_catalog_nodes(
        self,
        x_amz_target: XAmzTargetListSignalCatalogNodesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists of information about the signals (nodes) specified in a signal catalog. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException LimitExceededException;
                ValidationException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_signal_catalog_nodes(x_amz_target, request_options=request_options)
        )

    async def list_signal_catalogs(
        self,
        x_amz_target: XAmzTargetListSignalCatalogsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the created signal catalogs in an Amazon Web Services account. You can use to list information
        about each signal (node) specified in a signal catalog. This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_signal_catalogs(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags (metadata) you have assigned to the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def list_vehicles(
        self, x_amz_target: XAmzTargetListVehiclesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of summaries of created vehicles. This API operation uses pagination. Specify the nextToken
        parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_vehicles(x_amz_target, request_options=request_options))

    async def list_vehicles_in_fleet(
        self,
        x_amz_target: XAmzTargetListVehiclesInFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of summaries of all vehicles associated with a fleet. This API operation uses pagination.
        Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_vehicles_in_fleet(x_amz_target, request_options=request_options)
        )

    async def put_logging_options(
        self,
        x_amz_target: XAmzTargetPutLoggingOptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the logging option.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ThrottlingException
                ValidationException InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_logging_options(x_amz_target, request_options=request_options))

    async def register_account(
        self, x_amz_target: XAmzTargetRegisterAccountOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This API operation contains deprecated parameters. Register your account again without the Timestream
        resources parameter so that Amazon Web Services IoT FleetWise can remove the Timestream metadata stored. You
        should then pass the data destination into the CreateCampaign API operation. You must delete any existing
        campaigns that include an empty data destination before you register your account again. For more information,
        see the DeleteCampaign API operation. If you want to delete the Timestream inline policy from the service-linked
        role, such as to mitigate an overly permissive policy, you must first delete any existing campaigns. Then delete
        the service-linked role and register your account again to enable CloudWatch metrics. For more information, see
        DeleteServiceLinkedRole in the Identity and Access Management API Reference. Registers your Amazon Web Services
        account, IAM, and Amazon Timestream resources so Amazon Web Services IoT FleetWise can transfer your vehicle
        data to the Amazon Web Services Cloud. For more information, including step-by-step procedures, see Setting up
        Amazon Web Services IoT FleetWise. An Amazon Web Services account is not the same thing as a "user." A

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.register_account(x_amz_target, request_options=request_options))

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds to or modifies the tags of the given resource. Tags are metadata which can be used to manage a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes the given tags (metadata) from the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_campaign(
        self, x_amz_target: XAmzTargetUpdateCampaignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates a campaign.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ThrottlingException
                ValidationException InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_campaign(x_amz_target, request_options=request_options))

    async def update_decoder_manifest(
        self,
        x_amz_target: XAmzTargetUpdateDecoderManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a decoder manifest. A decoder manifest can only be updated when the status is DRAFT. Only ACTIVE
        decoder manifests can be associated with vehicles.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DecoderManifestValidationException;
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException
                InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_decoder_manifest(x_amz_target, request_options=request_options)
        )

    async def update_fleet(
        self, x_amz_target: XAmzTargetUpdateFleetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the description of an existing fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_fleet(x_amz_target, request_options=request_options))

    async def update_model_manifest(
        self,
        x_amz_target: XAmzTargetUpdateModelManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a vehicle model (model manifest). If created vehicles are associated with a vehicle model, it can't
        be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                InvalidSignalsException; ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_model_manifest(x_amz_target, request_options=request_options)
        )

    async def update_signal_catalog(
        self,
        x_amz_target: XAmzTargetUpdateSignalCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                InvalidNodeException; InvalidSignalsException; LimitExceededException; ValidationException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_signal_catalog(x_amz_target, request_options=request_options)
        )

    async def update_vehicle(
        self, x_amz_target: XAmzTargetUpdateVehicleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates a vehicle. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more
        information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_vehicle(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAwsIotFleetwiseWithRawResponse:
        return self._with_raw_response


class AwsIotFleetwiseWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_vehicle_fleet(
        self, x_amz_target: XAmzTargetAssociateVehicleFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateVehicleFleetErrorBody]:
        """Adds, or associates, a vehicle with a fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateVehicleFleet"),
            headers=[
                param[XAmzTargetAssociateVehicleFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_vehicle_fleet_error_mapper,
            request_options=request_options,
        )

    def batch_create_vehicle(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchCreateVehicleErrorBody]:
        """Creates a group, or batch, of vehicles. You must specify a decoder manifest and a vehicle model (model
        manifest) for each vehicle. For more information, see Create multiple vehicles (AWS CLI) in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchCreateVehicle"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_create_vehicle_error_mapper,
            request_options=request_options,
        )

    def batch_update_vehicle(
        self, x_amz_target: XAmzTargetBatchUpdateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchUpdateVehicleErrorBody]:
        """Updates a group, or batch, of vehicles. You must specify a decoder manifest and a vehicle model (model
        manifest) for each vehicle. For more information, see Update multiple vehicles (AWS CLI) in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchUpdateVehicle"),
            headers=[
                param[XAmzTargetBatchUpdateVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_update_vehicle_error_mapper,
            request_options=request_options,
        )

    def create_campaign(
        self, x_amz_target: XAmzTargetCreateCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCampaignErrorBody]:
        """Creates an orchestration of data collection rules. The Amazon Web Services IoT FleetWise Edge Agent software
        running in vehicles uses campaigns to decide how to collect and transfer data to the cloud. You create campaigns
        in the cloud. After you or your team approve campaigns, Amazon Web Services IoT FleetWise automatically deploys
        them to vehicles. For more information, see Collect and transfer data with campaigns in the Amazon Web Services
        IoT FleetWise Developer Guide. Access to certain Amazon Web Services IoT FleetWise features is currently gated.
        For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT
        FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCampaign"),
            headers=[
                param[XAmzTargetCreateCampaignOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_campaign_error_mapper,
            request_options=request_options,
        )

    def create_decoder_manifest(
        self, x_amz_target: XAmzTargetCreateDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDecoderManifestErrorBody]:
        """Creates the decoder manifest associated with a model manifest. To create a decoder manifest, the following
        must be true: Every signal decoder has a unique name. Each signal decoder is associated with a network
        interface. Each network interface has a unique ID. The signal decoders are specified in the model manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDecoderManifest"),
            headers=[
                param[XAmzTargetCreateDecoderManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_decoder_manifest_error_mapper,
            request_options=request_options,
        )

    def create_fleet(
        self, x_amz_target: XAmzTargetCreateFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateFleetErrorBody]:
        """Creates a fleet that represents a group of vehicles. You must create both a signal catalog and vehicles
        before you can create a fleet. For more information, see Fleets in the Amazon Web Services IoT FleetWise
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFleet"),
            headers=[
                param[XAmzTargetCreateFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_fleet_error_mapper,
            request_options=request_options,
        )

    def create_model_manifest(
        self, x_amz_target: XAmzTargetCreateModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateModelManifestErrorBody]:
        """Creates a vehicle model (model manifest) that specifies signals (attributes, branches, sensors, and
        actuators). For more information, see Vehicle models in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateModelManifest"),
            headers=[
                param[XAmzTargetCreateModelManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_model_manifest_error_mapper,
            request_options=request_options,
        )

    def create_signal_catalog(
        self, x_amz_target: XAmzTargetCreateSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateSignalCatalogErrorBody]:
        """Creates a collection of standardized signals that can be reused to create vehicle models.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateSignalCatalog"),
            headers=[
                param[XAmzTargetCreateSignalCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_signal_catalog_error_mapper,
            request_options=request_options,
        )

    def create_vehicle(
        self, x_amz_target: XAmzTargetCreateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateVehicleErrorBody]:
        """Creates a vehicle, which is an instance of a vehicle model (model manifest). Vehicles created from the same
        vehicle model consist of the same signals inherited from the vehicle model. If you have an existing Amazon Web
        Services IoT thing, you can use Amazon Web Services IoT FleetWise to create a vehicle and collect data from your
        thing. For more information, see Create a vehicle (AWS CLI) in the Amazon Web Services IoT FleetWise Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateVehicle"),
            headers=[
                param[XAmzTargetCreateVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_vehicle_error_mapper,
            request_options=request_options,
        )

    def delete_campaign(
        self, x_amz_target: XAmzTargetDeleteCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCampaignErrorBody]:
        """Deletes a data collection campaign. Deleting a campaign suspends all data collection and removes it from any
        vehicles.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCampaign"),
            headers=[
                param[XAmzTargetDeleteCampaignOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_campaign_error_mapper,
            request_options=request_options,
        )

    def delete_decoder_manifest(
        self, x_amz_target: XAmzTargetDeleteDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDecoderManifestErrorBody]:
        """Deletes a decoder manifest. You can't delete a decoder manifest if it has vehicles associated with it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDecoderManifest"),
            headers=[
                param[XAmzTargetDeleteDecoderManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_decoder_manifest_error_mapper,
            request_options=request_options,
        )

    def delete_fleet(
        self, x_amz_target: XAmzTargetDeleteFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFleetErrorBody]:
        """Deletes a fleet. Before you delete a fleet, all vehicles must be dissociated from the fleet. For more
        information, see Delete a fleet (AWS CLI) in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFleet"),
            headers=[
                param[XAmzTargetDeleteFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_fleet_error_mapper,
            request_options=request_options,
        )

    def delete_model_manifest(
        self, x_amz_target: XAmzTargetDeleteModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteModelManifestErrorBody]:
        """Deletes a vehicle model (model manifest).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteModelManifest"),
            headers=[
                param[XAmzTargetDeleteModelManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_model_manifest_error_mapper,
            request_options=request_options,
        )

    def delete_signal_catalog(
        self, x_amz_target: XAmzTargetDeleteSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteSignalCatalogErrorBody]:
        """Deletes a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSignalCatalog"),
            headers=[
                param[XAmzTargetDeleteSignalCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_signal_catalog_error_mapper,
            request_options=request_options,
        )

    def delete_vehicle(
        self, x_amz_target: XAmzTargetDeleteVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteVehicleErrorBody]:
        """Deletes a vehicle and removes it from any campaigns.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteVehicle"),
            headers=[
                param[XAmzTargetDeleteVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_vehicle_error_mapper,
            request_options=request_options,
        )

    def disassociate_vehicle_fleet(
        self,
        x_amz_target: XAmzTargetDisassociateVehicleFleetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateVehicleFleetErrorBody]:
        """Removes, or disassociates, a vehicle from a fleet. Disassociating a vehicle from a fleet doesn't delete the
        vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateVehicleFleet"),
            headers=[
                param[XAmzTargetDisassociateVehicleFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_vehicle_fleet_error_mapper,
            request_options=request_options,
        )

    def get_campaign(
        self, x_amz_target: XAmzTargetGetCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCampaignErrorBody]:
        """Retrieves information about a campaign. Access to certain Amazon Web Services IoT FleetWise features is
        currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCampaign"),
            headers=[
                param[XAmzTargetGetCampaignOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_campaign_error_mapper,
            request_options=request_options,
        )

    def get_decoder_manifest(
        self, x_amz_target: XAmzTargetGetDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDecoderManifestErrorBody]:
        """Retrieves information about a created decoder manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDecoderManifest"),
            headers=[
                param[XAmzTargetGetDecoderManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_decoder_manifest_error_mapper,
            request_options=request_options,
        )

    def get_fleet(
        self, x_amz_target: XAmzTargetGetFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetFleetErrorBody]:
        """Retrieves information about a fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetFleet"),
            headers=[
                param[XAmzTargetGetFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_fleet_error_mapper,
            request_options=request_options,
        )

    def get_logging_options(
        self, x_amz_target: XAmzTargetGetLoggingOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLoggingOptionsErrorBody]:
        """Retrieves the logging options.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoggingOptions"),
            headers=[
                param[XAmzTargetGetLoggingOptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_logging_options_error_mapper,
            request_options=request_options,
        )

    def get_model_manifest(
        self, x_amz_target: XAmzTargetGetModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetModelManifestErrorBody]:
        """Retrieves information about a vehicle model (model manifest).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetModelManifest"),
            headers=[
                param[XAmzTargetGetModelManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_model_manifest_error_mapper,
            request_options=request_options,
        )

    def get_register_account_status(
        self,
        x_amz_target: XAmzTargetGetRegisterAccountStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRegisterAccountStatusErrorBody]:
        """Retrieves information about the status of registering your Amazon Web Services account, IAM, and Amazon
        Timestream resources so that Amazon Web Services IoT FleetWise can transfer your vehicle data to the Amazon Web
        Services Cloud. For more information, including step-by-step procedures, see Setting up Amazon Web Services IoT
        FleetWise. This API operation doesn't require input parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRegisterAccountStatus"),
            headers=[
                param[XAmzTargetGetRegisterAccountStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_register_account_status_error_mapper,
            request_options=request_options,
        )

    def get_signal_catalog(
        self, x_amz_target: XAmzTargetGetSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSignalCatalogErrorBody]:
        """Retrieves information about a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSignalCatalog"),
            headers=[
                param[XAmzTargetGetSignalCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_signal_catalog_error_mapper,
            request_options=request_options,
        )

    def get_vehicle(
        self, x_amz_target: XAmzTargetGetVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetVehicleErrorBody]:
        """Retrieves information about a vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetVehicle"),
            headers=[
                param[XAmzTargetGetVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_vehicle_error_mapper,
            request_options=request_options,
        )

    def get_vehicle_status(
        self, x_amz_target: XAmzTargetGetVehicleStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetVehicleStatusErrorBody]:
        """Retrieves information about the status of campaigns, decoder manifests, or state templates associated with a
        vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetVehicleStatus"),
            headers=[
                param[XAmzTargetGetVehicleStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_vehicle_status_error_mapper,
            request_options=request_options,
        )

    def import_decoder_manifest(
        self, x_amz_target: XAmzTargetImportDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportDecoderManifestErrorBody]:
        """Creates a decoder manifest using your existing CAN DBC file from your local device. The CAN signal name must
        be unique and not repeated across CAN message definitions in a .dbc file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportDecoderManifest"),
            headers=[
                param[XAmzTargetImportDecoderManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=import_decoder_manifest_error_mapper,
            request_options=request_options,
        )

    def import_signal_catalog(
        self, x_amz_target: XAmzTargetImportSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportSignalCatalogErrorBody]:
        """Creates a signal catalog using your existing VSS formatted content from your local device.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportSignalCatalog"),
            headers=[
                param[XAmzTargetImportSignalCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=import_signal_catalog_error_mapper,
            request_options=request_options,
        )

    def list_campaigns(
        self, x_amz_target: XAmzTargetListCampaignsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListCampaignsErrorBody]:
        """Lists information about created campaigns. This API operation uses pagination. Specify the nextToken
        parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCampaigns"),
            headers=[
                param[XAmzTargetListCampaignsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_campaigns_error_mapper,
            request_options=request_options,
        )

    def list_decoder_manifest_network_interfaces(
        self,
        x_amz_target: XAmzTargetListDecoderManifestNetworkInterfacesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDecoderManifestNetworkInterfacesErrorBody]:
        """Lists the network interfaces specified in a decoder manifest. This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDecoderManifestNetworkInterfaces"),
            headers=[
                param[XAmzTargetListDecoderManifestNetworkInterfacesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_decoder_manifest_network_interfaces_error_mapper,
            request_options=request_options,
        )

    def list_decoder_manifest_signals(
        self,
        x_amz_target: XAmzTargetListDecoderManifestSignalsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDecoderManifestSignalsErrorBody]:
        """A list of information about signal decoders specified in a decoder manifest. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDecoderManifestSignals"),
            headers=[
                param[XAmzTargetListDecoderManifestSignalsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_decoder_manifest_signals_error_mapper,
            request_options=request_options,
        )

    def list_decoder_manifests(
        self, x_amz_target: XAmzTargetListDecoderManifestsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDecoderManifestsErrorBody]:
        """Lists decoder manifests. This API operation uses pagination. Specify the nextToken parameter in the request
        to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDecoderManifests"),
            headers=[
                param[XAmzTargetListDecoderManifestsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_decoder_manifests_error_mapper,
            request_options=request_options,
        )

    def list_fleets(
        self, x_amz_target: XAmzTargetListFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFleetsErrorBody]:
        """Retrieves information for each created fleet in an Amazon Web Services account. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFleets"),
            headers=[
                param[XAmzTargetListFleetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_fleets_error_mapper,
            request_options=request_options,
        )

    def list_fleets_for_vehicle(
        self, x_amz_target: XAmzTargetListFleetsForVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFleetsForVehicleErrorBody]:
        """Retrieves a list of IDs for all fleets that the vehicle is associated with. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFleetsForVehicle"),
            headers=[
                param[XAmzTargetListFleetsForVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_fleets_for_vehicle_error_mapper,
            request_options=request_options,
        )

    def list_model_manifest_nodes(
        self,
        x_amz_target: XAmzTargetListModelManifestNodesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListModelManifestNodesErrorBody]:
        """Lists information about nodes specified in a vehicle model (model manifest). This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListModelManifestNodes"),
            headers=[
                param[XAmzTargetListModelManifestNodesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_model_manifest_nodes_error_mapper,
            request_options=request_options,
        )

    def list_model_manifests(
        self, x_amz_target: XAmzTargetListModelManifestsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListModelManifestsErrorBody]:
        """Retrieves a list of vehicle models (model manifests). This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListModelManifests"),
            headers=[
                param[XAmzTargetListModelManifestsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_model_manifests_error_mapper,
            request_options=request_options,
        )

    def list_signal_catalog_nodes(
        self,
        x_amz_target: XAmzTargetListSignalCatalogNodesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSignalCatalogNodesErrorBody]:
        """Lists of information about the signals (nodes) specified in a signal catalog. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSignalCatalogNodes"),
            headers=[
                param[XAmzTargetListSignalCatalogNodesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_signal_catalog_nodes_error_mapper,
            request_options=request_options,
        )

    def list_signal_catalogs(
        self, x_amz_target: XAmzTargetListSignalCatalogsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSignalCatalogsErrorBody]:
        """Lists all the created signal catalogs in an Amazon Web Services account. You can use to list information
        about each signal (node) specified in a signal catalog. This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSignalCatalogs"),
            headers=[
                param[XAmzTargetListSignalCatalogsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_signal_catalogs_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists the tags (metadata) you have assigned to the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_vehicles(
        self, x_amz_target: XAmzTargetListVehiclesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListVehiclesErrorBody]:
        """Retrieves a list of summaries of created vehicles. This API operation uses pagination. Specify the nextToken
        parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListVehicles"),
            headers=[
                param[XAmzTargetListVehiclesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_vehicles_error_mapper,
            request_options=request_options,
        )

    def list_vehicles_in_fleet(
        self, x_amz_target: XAmzTargetListVehiclesInFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListVehiclesInFleetErrorBody]:
        """Retrieves a list of summaries of all vehicles associated with a fleet. This API operation uses pagination.
        Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListVehiclesInFleet"),
            headers=[
                param[XAmzTargetListVehiclesInFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_vehicles_in_fleet_error_mapper,
            request_options=request_options,
        )

    def put_logging_options(
        self, x_amz_target: XAmzTargetPutLoggingOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutLoggingOptionsErrorBody]:
        """Creates or updates the logging option.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLoggingOptions"),
            headers=[
                param[XAmzTargetPutLoggingOptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_logging_options_error_mapper,
            request_options=request_options,
        )

    def register_account(
        self, x_amz_target: XAmzTargetRegisterAccountOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RegisterAccountErrorBody]:
        """This API operation contains deprecated parameters. Register your account again without the Timestream
        resources parameter so that Amazon Web Services IoT FleetWise can remove the Timestream metadata stored. You
        should then pass the data destination into the CreateCampaign API operation. You must delete any existing
        campaigns that include an empty data destination before you register your account again. For more information,
        see the DeleteCampaign API operation. If you want to delete the Timestream inline policy from the service-linked
        role, such as to mitigate an overly permissive policy, you must first delete any existing campaigns. Then delete
        the service-linked role and register your account again to enable CloudWatch metrics. For more information, see
        DeleteServiceLinkedRole in the Identity and Access Management API Reference. Registers your Amazon Web Services
        account, IAM, and Amazon Timestream resources so Amazon Web Services IoT FleetWise can transfer your vehicle
        data to the Amazon Web Services Cloud. For more information, including step-by-step procedures, see Setting up
        Amazon Web Services IoT FleetWise. An Amazon Web Services account is not the same thing as a "user." A

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterAccount"),
            headers=[
                param[XAmzTargetRegisterAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_account_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds to or modifies the tags of the given resource. Tags are metadata which can be used to manage a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the given tags (metadata) from the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_campaign(
        self, x_amz_target: XAmzTargetUpdateCampaignOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateCampaignErrorBody]:
        """Updates a campaign.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCampaign"),
            headers=[
                param[XAmzTargetUpdateCampaignOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_campaign_error_mapper,
            request_options=request_options,
        )

    def update_decoder_manifest(
        self, x_amz_target: XAmzTargetUpdateDecoderManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDecoderManifestErrorBody]:
        """Updates a decoder manifest. A decoder manifest can only be updated when the status is DRAFT. Only ACTIVE
        decoder manifests can be associated with vehicles.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDecoderManifest"),
            headers=[
                param[XAmzTargetUpdateDecoderManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_decoder_manifest_error_mapper,
            request_options=request_options,
        )

    def update_fleet(
        self, x_amz_target: XAmzTargetUpdateFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateFleetErrorBody]:
        """Updates the description of an existing fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFleet"),
            headers=[
                param[XAmzTargetUpdateFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_fleet_error_mapper,
            request_options=request_options,
        )

    def update_model_manifest(
        self, x_amz_target: XAmzTargetUpdateModelManifestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateModelManifestErrorBody]:
        """Updates a vehicle model (model manifest). If created vehicles are associated with a vehicle model, it can't
        be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateModelManifest"),
            headers=[
                param[XAmzTargetUpdateModelManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_model_manifest_error_mapper,
            request_options=request_options,
        )

    def update_signal_catalog(
        self, x_amz_target: XAmzTargetUpdateSignalCatalogOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateSignalCatalogErrorBody]:
        """Updates a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSignalCatalog"),
            headers=[
                param[XAmzTargetUpdateSignalCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_signal_catalog_error_mapper,
            request_options=request_options,
        )

    def update_vehicle(
        self, x_amz_target: XAmzTargetUpdateVehicleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateVehicleErrorBody]:
        """Updates a vehicle. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more
        information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateVehicle"),
            headers=[
                param[XAmzTargetUpdateVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_vehicle_error_mapper,
            request_options=request_options,
        )


class AsyncAwsIotFleetwiseWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_vehicle_fleet(
        self,
        x_amz_target: XAmzTargetAssociateVehicleFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateVehicleFleetErrorBody]:
        """Adds, or associates, a vehicle with a fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateVehicleFleet"),
            headers=[
                param[XAmzTargetAssociateVehicleFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_vehicle_fleet_error_mapper,
            request_options=request_options,
        )

    async def batch_create_vehicle(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchCreateVehicleErrorBody]:
        """Creates a group, or batch, of vehicles. You must specify a decoder manifest and a vehicle model (model
        manifest) for each vehicle. For more information, see Create multiple vehicles (AWS CLI) in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchCreateVehicle"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_create_vehicle_error_mapper,
            request_options=request_options,
        )

    async def batch_update_vehicle(
        self,
        x_amz_target: XAmzTargetBatchUpdateVehicleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchUpdateVehicleErrorBody]:
        """Updates a group, or batch, of vehicles. You must specify a decoder manifest and a vehicle model (model
        manifest) for each vehicle. For more information, see Update multiple vehicles (AWS CLI) in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchUpdateVehicle"),
            headers=[
                param[XAmzTargetBatchUpdateVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_update_vehicle_error_mapper,
            request_options=request_options,
        )

    async def create_campaign(
        self, x_amz_target: XAmzTargetCreateCampaignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCampaignErrorBody]:
        """Creates an orchestration of data collection rules. The Amazon Web Services IoT FleetWise Edge Agent software
        running in vehicles uses campaigns to decide how to collect and transfer data to the cloud. You create campaigns
        in the cloud. After you or your team approve campaigns, Amazon Web Services IoT FleetWise automatically deploys
        them to vehicles. For more information, see Collect and transfer data with campaigns in the Amazon Web Services
        IoT FleetWise Developer Guide. Access to certain Amazon Web Services IoT FleetWise features is currently gated.
        For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT
        FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCampaign"),
            headers=[
                param[XAmzTargetCreateCampaignOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_campaign_error_mapper,
            request_options=request_options,
        )

    async def create_decoder_manifest(
        self,
        x_amz_target: XAmzTargetCreateDecoderManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDecoderManifestErrorBody]:
        """Creates the decoder manifest associated with a model manifest. To create a decoder manifest, the following
        must be true: Every signal decoder has a unique name. Each signal decoder is associated with a network
        interface. Each network interface has a unique ID. The signal decoders are specified in the model manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDecoderManifest"),
            headers=[
                param[XAmzTargetCreateDecoderManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_decoder_manifest_error_mapper,
            request_options=request_options,
        )

    async def create_fleet(
        self, x_amz_target: XAmzTargetCreateFleetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateFleetErrorBody]:
        """Creates a fleet that represents a group of vehicles. You must create both a signal catalog and vehicles
        before you can create a fleet. For more information, see Fleets in the Amazon Web Services IoT FleetWise
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFleet"),
            headers=[
                param[XAmzTargetCreateFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_fleet_error_mapper,
            request_options=request_options,
        )

    async def create_model_manifest(
        self,
        x_amz_target: XAmzTargetCreateModelManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateModelManifestErrorBody]:
        """Creates a vehicle model (model manifest) that specifies signals (attributes, branches, sensors, and
        actuators). For more information, see Vehicle models in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateModelManifest"),
            headers=[
                param[XAmzTargetCreateModelManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_model_manifest_error_mapper,
            request_options=request_options,
        )

    async def create_signal_catalog(
        self,
        x_amz_target: XAmzTargetCreateSignalCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSignalCatalogErrorBody]:
        """Creates a collection of standardized signals that can be reused to create vehicle models.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateSignalCatalog"),
            headers=[
                param[XAmzTargetCreateSignalCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_signal_catalog_error_mapper,
            request_options=request_options,
        )

    async def create_vehicle(
        self, x_amz_target: XAmzTargetCreateVehicleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateVehicleErrorBody]:
        """Creates a vehicle, which is an instance of a vehicle model (model manifest). Vehicles created from the same
        vehicle model consist of the same signals inherited from the vehicle model. If you have an existing Amazon Web
        Services IoT thing, you can use Amazon Web Services IoT FleetWise to create a vehicle and collect data from your
        thing. For more information, see Create a vehicle (AWS CLI) in the Amazon Web Services IoT FleetWise Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateVehicle"),
            headers=[
                param[XAmzTargetCreateVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_vehicle_error_mapper,
            request_options=request_options,
        )

    async def delete_campaign(
        self, x_amz_target: XAmzTargetDeleteCampaignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCampaignErrorBody]:
        """Deletes a data collection campaign. Deleting a campaign suspends all data collection and removes it from any
        vehicles.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCampaign"),
            headers=[
                param[XAmzTargetDeleteCampaignOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_campaign_error_mapper,
            request_options=request_options,
        )

    async def delete_decoder_manifest(
        self,
        x_amz_target: XAmzTargetDeleteDecoderManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDecoderManifestErrorBody]:
        """Deletes a decoder manifest. You can't delete a decoder manifest if it has vehicles associated with it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDecoderManifest"),
            headers=[
                param[XAmzTargetDeleteDecoderManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_decoder_manifest_error_mapper,
            request_options=request_options,
        )

    async def delete_fleet(
        self, x_amz_target: XAmzTargetDeleteFleetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFleetErrorBody]:
        """Deletes a fleet. Before you delete a fleet, all vehicles must be dissociated from the fleet. For more
        information, see Delete a fleet (AWS CLI) in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFleet"),
            headers=[
                param[XAmzTargetDeleteFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_fleet_error_mapper,
            request_options=request_options,
        )

    async def delete_model_manifest(
        self,
        x_amz_target: XAmzTargetDeleteModelManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteModelManifestErrorBody]:
        """Deletes a vehicle model (model manifest).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteModelManifest"),
            headers=[
                param[XAmzTargetDeleteModelManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_model_manifest_error_mapper,
            request_options=request_options,
        )

    async def delete_signal_catalog(
        self,
        x_amz_target: XAmzTargetDeleteSignalCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSignalCatalogErrorBody]:
        """Deletes a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSignalCatalog"),
            headers=[
                param[XAmzTargetDeleteSignalCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_signal_catalog_error_mapper,
            request_options=request_options,
        )

    async def delete_vehicle(
        self, x_amz_target: XAmzTargetDeleteVehicleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteVehicleErrorBody]:
        """Deletes a vehicle and removes it from any campaigns.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteVehicle"),
            headers=[
                param[XAmzTargetDeleteVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_vehicle_error_mapper,
            request_options=request_options,
        )

    async def disassociate_vehicle_fleet(
        self,
        x_amz_target: XAmzTargetDisassociateVehicleFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateVehicleFleetErrorBody]:
        """Removes, or disassociates, a vehicle from a fleet. Disassociating a vehicle from a fleet doesn't delete the
        vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateVehicleFleet"),
            headers=[
                param[XAmzTargetDisassociateVehicleFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_vehicle_fleet_error_mapper,
            request_options=request_options,
        )

    async def get_campaign(
        self, x_amz_target: XAmzTargetGetCampaignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCampaignErrorBody]:
        """Retrieves information about a campaign. Access to certain Amazon Web Services IoT FleetWise features is
        currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCampaign"),
            headers=[
                param[XAmzTargetGetCampaignOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_campaign_error_mapper,
            request_options=request_options,
        )

    async def get_decoder_manifest(
        self,
        x_amz_target: XAmzTargetGetDecoderManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDecoderManifestErrorBody]:
        """Retrieves information about a created decoder manifest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDecoderManifest"),
            headers=[
                param[XAmzTargetGetDecoderManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_decoder_manifest_error_mapper,
            request_options=request_options,
        )

    async def get_fleet(
        self, x_amz_target: XAmzTargetGetFleetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetFleetErrorBody]:
        """Retrieves information about a fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetFleet"),
            headers=[
                param[XAmzTargetGetFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_fleet_error_mapper,
            request_options=request_options,
        )

    async def get_logging_options(
        self,
        x_amz_target: XAmzTargetGetLoggingOptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLoggingOptionsErrorBody]:
        """Retrieves the logging options.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLoggingOptions"),
            headers=[
                param[XAmzTargetGetLoggingOptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_logging_options_error_mapper,
            request_options=request_options,
        )

    async def get_model_manifest(
        self, x_amz_target: XAmzTargetGetModelManifestOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetModelManifestErrorBody]:
        """Retrieves information about a vehicle model (model manifest).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetModelManifest"),
            headers=[
                param[XAmzTargetGetModelManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_model_manifest_error_mapper,
            request_options=request_options,
        )

    async def get_register_account_status(
        self,
        x_amz_target: XAmzTargetGetRegisterAccountStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRegisterAccountStatusErrorBody]:
        """Retrieves information about the status of registering your Amazon Web Services account, IAM, and Amazon
        Timestream resources so that Amazon Web Services IoT FleetWise can transfer your vehicle data to the Amazon Web
        Services Cloud. For more information, including step-by-step procedures, see Setting up Amazon Web Services IoT
        FleetWise. This API operation doesn't require input parameters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRegisterAccountStatus"),
            headers=[
                param[XAmzTargetGetRegisterAccountStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_register_account_status_error_mapper,
            request_options=request_options,
        )

    async def get_signal_catalog(
        self, x_amz_target: XAmzTargetGetSignalCatalogOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSignalCatalogErrorBody]:
        """Retrieves information about a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSignalCatalog"),
            headers=[
                param[XAmzTargetGetSignalCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_signal_catalog_error_mapper,
            request_options=request_options,
        )

    async def get_vehicle(
        self, x_amz_target: XAmzTargetGetVehicleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetVehicleErrorBody]:
        """Retrieves information about a vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetVehicle"),
            headers=[
                param[XAmzTargetGetVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_vehicle_error_mapper,
            request_options=request_options,
        )

    async def get_vehicle_status(
        self, x_amz_target: XAmzTargetGetVehicleStatusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetVehicleStatusErrorBody]:
        """Retrieves information about the status of campaigns, decoder manifests, or state templates associated with a
        vehicle.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetVehicleStatus"),
            headers=[
                param[XAmzTargetGetVehicleStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_vehicle_status_error_mapper,
            request_options=request_options,
        )

    async def import_decoder_manifest(
        self,
        x_amz_target: XAmzTargetImportDecoderManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ImportDecoderManifestErrorBody]:
        """Creates a decoder manifest using your existing CAN DBC file from your local device. The CAN signal name must
        be unique and not repeated across CAN message definitions in a .dbc file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportDecoderManifest"),
            headers=[
                param[XAmzTargetImportDecoderManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=import_decoder_manifest_error_mapper,
            request_options=request_options,
        )

    async def import_signal_catalog(
        self,
        x_amz_target: XAmzTargetImportSignalCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ImportSignalCatalogErrorBody]:
        """Creates a signal catalog using your existing VSS formatted content from your local device.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportSignalCatalog"),
            headers=[
                param[XAmzTargetImportSignalCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=import_signal_catalog_error_mapper,
            request_options=request_options,
        )

    async def list_campaigns(
        self, x_amz_target: XAmzTargetListCampaignsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListCampaignsErrorBody]:
        """Lists information about created campaigns. This API operation uses pagination. Specify the nextToken
        parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCampaigns"),
            headers=[
                param[XAmzTargetListCampaignsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_campaigns_error_mapper,
            request_options=request_options,
        )

    async def list_decoder_manifest_network_interfaces(
        self,
        x_amz_target: XAmzTargetListDecoderManifestNetworkInterfacesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDecoderManifestNetworkInterfacesErrorBody]:
        """Lists the network interfaces specified in a decoder manifest. This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDecoderManifestNetworkInterfaces"),
            headers=[
                param[XAmzTargetListDecoderManifestNetworkInterfacesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_decoder_manifest_network_interfaces_error_mapper,
            request_options=request_options,
        )

    async def list_decoder_manifest_signals(
        self,
        x_amz_target: XAmzTargetListDecoderManifestSignalsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDecoderManifestSignalsErrorBody]:
        """A list of information about signal decoders specified in a decoder manifest. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDecoderManifestSignals"),
            headers=[
                param[XAmzTargetListDecoderManifestSignalsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_decoder_manifest_signals_error_mapper,
            request_options=request_options,
        )

    async def list_decoder_manifests(
        self,
        x_amz_target: XAmzTargetListDecoderManifestsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDecoderManifestsErrorBody]:
        """Lists decoder manifests. This API operation uses pagination. Specify the nextToken parameter in the request
        to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDecoderManifests"),
            headers=[
                param[XAmzTargetListDecoderManifestsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_decoder_manifests_error_mapper,
            request_options=request_options,
        )

    async def list_fleets(
        self, x_amz_target: XAmzTargetListFleetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFleetsErrorBody]:
        """Retrieves information for each created fleet in an Amazon Web Services account. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFleets"),
            headers=[
                param[XAmzTargetListFleetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_fleets_error_mapper,
            request_options=request_options,
        )

    async def list_fleets_for_vehicle(
        self,
        x_amz_target: XAmzTargetListFleetsForVehicleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFleetsForVehicleErrorBody]:
        """Retrieves a list of IDs for all fleets that the vehicle is associated with. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFleetsForVehicle"),
            headers=[
                param[XAmzTargetListFleetsForVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_fleets_for_vehicle_error_mapper,
            request_options=request_options,
        )

    async def list_model_manifest_nodes(
        self,
        x_amz_target: XAmzTargetListModelManifestNodesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListModelManifestNodesErrorBody]:
        """Lists information about nodes specified in a vehicle model (model manifest). This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListModelManifestNodes"),
            headers=[
                param[XAmzTargetListModelManifestNodesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_model_manifest_nodes_error_mapper,
            request_options=request_options,
        )

    async def list_model_manifests(
        self,
        x_amz_target: XAmzTargetListModelManifestsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListModelManifestsErrorBody]:
        """Retrieves a list of vehicle models (model manifests). This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListModelManifests"),
            headers=[
                param[XAmzTargetListModelManifestsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_model_manifests_error_mapper,
            request_options=request_options,
        )

    async def list_signal_catalog_nodes(
        self,
        x_amz_target: XAmzTargetListSignalCatalogNodesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSignalCatalogNodesErrorBody]:
        """Lists of information about the signals (nodes) specified in a signal catalog. This API operation uses
        pagination. Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSignalCatalogNodes"),
            headers=[
                param[XAmzTargetListSignalCatalogNodesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_signal_catalog_nodes_error_mapper,
            request_options=request_options,
        )

    async def list_signal_catalogs(
        self,
        x_amz_target: XAmzTargetListSignalCatalogsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSignalCatalogsErrorBody]:
        """Lists all the created signal catalogs in an Amazon Web Services account. You can use to list information
        about each signal (node) specified in a signal catalog. This API operation uses pagination. Specify the
        nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSignalCatalogs"),
            headers=[
                param[XAmzTargetListSignalCatalogsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_signal_catalogs_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists the tags (metadata) you have assigned to the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_vehicles(
        self, x_amz_target: XAmzTargetListVehiclesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListVehiclesErrorBody]:
        """Retrieves a list of summaries of created vehicles. This API operation uses pagination. Specify the nextToken
        parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListVehicles"),
            headers=[
                param[XAmzTargetListVehiclesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_vehicles_error_mapper,
            request_options=request_options,
        )

    async def list_vehicles_in_fleet(
        self,
        x_amz_target: XAmzTargetListVehiclesInFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListVehiclesInFleetErrorBody]:
        """Retrieves a list of summaries of all vehicles associated with a fleet. This API operation uses pagination.
        Specify the nextToken parameter in the request to return more results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListVehiclesInFleet"),
            headers=[
                param[XAmzTargetListVehiclesInFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_vehicles_in_fleet_error_mapper,
            request_options=request_options,
        )

    async def put_logging_options(
        self,
        x_amz_target: XAmzTargetPutLoggingOptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutLoggingOptionsErrorBody]:
        """Creates or updates the logging option.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLoggingOptions"),
            headers=[
                param[XAmzTargetPutLoggingOptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_logging_options_error_mapper,
            request_options=request_options,
        )

    async def register_account(
        self, x_amz_target: XAmzTargetRegisterAccountOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RegisterAccountErrorBody]:
        """This API operation contains deprecated parameters. Register your account again without the Timestream
        resources parameter so that Amazon Web Services IoT FleetWise can remove the Timestream metadata stored. You
        should then pass the data destination into the CreateCampaign API operation. You must delete any existing
        campaigns that include an empty data destination before you register your account again. For more information,
        see the DeleteCampaign API operation. If you want to delete the Timestream inline policy from the service-linked
        role, such as to mitigate an overly permissive policy, you must first delete any existing campaigns. Then delete
        the service-linked role and register your account again to enable CloudWatch metrics. For more information, see
        DeleteServiceLinkedRole in the Identity and Access Management API Reference. Registers your Amazon Web Services
        account, IAM, and Amazon Timestream resources so Amazon Web Services IoT FleetWise can transfer your vehicle
        data to the Amazon Web Services Cloud. For more information, including step-by-step procedures, see Setting up
        Amazon Web Services IoT FleetWise. An Amazon Web Services account is not the same thing as a "user." A

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterAccount"),
            headers=[
                param[XAmzTargetRegisterAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_account_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds to or modifies the tags of the given resource. Tags are metadata which can be used to manage a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the given tags (metadata) from the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_campaign(
        self, x_amz_target: XAmzTargetUpdateCampaignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateCampaignErrorBody]:
        """Updates a campaign.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCampaign"),
            headers=[
                param[XAmzTargetUpdateCampaignOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_campaign_error_mapper,
            request_options=request_options,
        )

    async def update_decoder_manifest(
        self,
        x_amz_target: XAmzTargetUpdateDecoderManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDecoderManifestErrorBody]:
        """Updates a decoder manifest. A decoder manifest can only be updated when the status is DRAFT. Only ACTIVE
        decoder manifests can be associated with vehicles.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDecoderManifest"),
            headers=[
                param[XAmzTargetUpdateDecoderManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_decoder_manifest_error_mapper,
            request_options=request_options,
        )

    async def update_fleet(
        self, x_amz_target: XAmzTargetUpdateFleetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateFleetErrorBody]:
        """Updates the description of an existing fleet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFleet"),
            headers=[
                param[XAmzTargetUpdateFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_fleet_error_mapper,
            request_options=request_options,
        )

    async def update_model_manifest(
        self,
        x_amz_target: XAmzTargetUpdateModelManifestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateModelManifestErrorBody]:
        """Updates a vehicle model (model manifest). If created vehicles are associated with a vehicle model, it can't
        be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateModelManifest"),
            headers=[
                param[XAmzTargetUpdateModelManifestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_model_manifest_error_mapper,
            request_options=request_options,
        )

    async def update_signal_catalog(
        self,
        x_amz_target: XAmzTargetUpdateSignalCatalogOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSignalCatalogErrorBody]:
        """Updates a signal catalog.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSignalCatalog"),
            headers=[
                param[XAmzTargetUpdateSignalCatalogOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_signal_catalog_error_mapper,
            request_options=request_options,
        )

    async def update_vehicle(
        self, x_amz_target: XAmzTargetUpdateVehicleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateVehicleErrorBody]:
        """Updates a vehicle. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more
        information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise
        Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateVehicle"),
            headers=[
                param[XAmzTargetUpdateVehicleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_vehicle_error_mapper,
            request_options=request_options,
        )
