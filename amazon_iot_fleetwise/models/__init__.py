from . import enums
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .access_denied_exception_error import AccessDeniedExceptionError, AccessDeniedExceptionErrorDict
from .actuator import Actuator, ActuatorDict
from .associate_vehicle_fleet_request import AssociateVehicleFleetRequest, AssociateVehicleFleetRequestDict
from .attribute import Attribute, AttributeDict
from .batch_create_vehicle_request import BatchCreateVehicleRequest, BatchCreateVehicleRequestDict
from .batch_create_vehicle_response import BatchCreateVehicleResponse, BatchCreateVehicleResponseDict
from .batch_update_vehicle_request import BatchUpdateVehicleRequest, BatchUpdateVehicleRequestDict
from .batch_update_vehicle_response import BatchUpdateVehicleResponse, BatchUpdateVehicleResponseDict
from .branch import Branch, BranchDict
from .campaign_summary import CampaignSummary, CampaignSummaryDict
from .can_dbc_definition import CanDbcDefinition, CanDbcDefinitionDict
from .can_interface import CanInterface, CanInterfaceDict
from .can_signal import CanSignal, CanSignalDict
from .cloud_watch_log_delivery_options import CloudWatchLogDeliveryOptions, CloudWatchLogDeliveryOptionsDict
from .collection_scheme import CollectionScheme, CollectionSchemeDict
from .condition_based_collection_scheme import ConditionBasedCollectionScheme, ConditionBasedCollectionSchemeDict
from .condition_based_signal_fetch_config import ConditionBasedSignalFetchConfig, ConditionBasedSignalFetchConfigDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .conflict_exception_error import ConflictExceptionError, ConflictExceptionErrorDict
from .create_campaign_request import CreateCampaignRequest, CreateCampaignRequestDict
from .create_campaign_response import CreateCampaignResponse, CreateCampaignResponseDict
from .create_decoder_manifest_request import CreateDecoderManifestRequest, CreateDecoderManifestRequestDict
from .create_decoder_manifest_response import CreateDecoderManifestResponse, CreateDecoderManifestResponseDict
from .create_fleet_request import CreateFleetRequest, CreateFleetRequestDict
from .create_fleet_response import CreateFleetResponse, CreateFleetResponseDict
from .create_model_manifest_request import CreateModelManifestRequest, CreateModelManifestRequestDict
from .create_model_manifest_response import CreateModelManifestResponse, CreateModelManifestResponseDict
from .create_signal_catalog_request import CreateSignalCatalogRequest, CreateSignalCatalogRequestDict
from .create_signal_catalog_response import CreateSignalCatalogResponse, CreateSignalCatalogResponseDict
from .create_state_template_request import CreateStateTemplateRequest, CreateStateTemplateRequestDict
from .create_state_template_response import CreateStateTemplateResponse, CreateStateTemplateResponseDict
from .create_vehicle_error import CreateVehicleError, CreateVehicleErrorDict
from .create_vehicle_request import CreateVehicleRequest, CreateVehicleRequestDict
from .create_vehicle_request_item import CreateVehicleRequestItem, CreateVehicleRequestItemDict
from .create_vehicle_response import CreateVehicleResponse, CreateVehicleResponseDict
from .create_vehicle_response_item import CreateVehicleResponseItem, CreateVehicleResponseItemDict
from .custom_decoding_interface import CustomDecodingInterface, CustomDecodingInterfaceDict
from .custom_decoding_signal import CustomDecodingSignal, CustomDecodingSignalDict
from .custom_property import CustomProperty, CustomPropertyDict
from .custom_struct import CustomStruct, CustomStructDict
from .data_destination_config import DataDestinationConfig, DataDestinationConfigDict
from .data_partition import DataPartition, DataPartitionDict
from .data_partition_storage_options import DataPartitionStorageOptions, DataPartitionStorageOptionsDict
from .data_partition_upload_options import DataPartitionUploadOptions, DataPartitionUploadOptionsDict
from .decoder_manifest_summary import DecoderManifestSummary, DecoderManifestSummaryDict
from .decoder_manifest_validation_exception import (
    DecoderManifestValidationException,
    DecoderManifestValidationExceptionDict,
)
from .decoder_manifest_validation_exception_error import (
    DecoderManifestValidationExceptionError,
    DecoderManifestValidationExceptionErrorDict,
)
from .delete_campaign_request import DeleteCampaignRequest, DeleteCampaignRequestDict
from .delete_campaign_response import DeleteCampaignResponse, DeleteCampaignResponseDict
from .delete_decoder_manifest_request import DeleteDecoderManifestRequest, DeleteDecoderManifestRequestDict
from .delete_decoder_manifest_response import DeleteDecoderManifestResponse, DeleteDecoderManifestResponseDict
from .delete_fleet_request import DeleteFleetRequest, DeleteFleetRequestDict
from .delete_fleet_response import DeleteFleetResponse, DeleteFleetResponseDict
from .delete_model_manifest_request import DeleteModelManifestRequest, DeleteModelManifestRequestDict
from .delete_model_manifest_response import DeleteModelManifestResponse, DeleteModelManifestResponseDict
from .delete_signal_catalog_request import DeleteSignalCatalogRequest, DeleteSignalCatalogRequestDict
from .delete_signal_catalog_response import DeleteSignalCatalogResponse, DeleteSignalCatalogResponseDict
from .delete_state_template_request import DeleteStateTemplateRequest, DeleteStateTemplateRequestDict
from .delete_state_template_response import DeleteStateTemplateResponse, DeleteStateTemplateResponseDict
from .delete_vehicle_request import DeleteVehicleRequest, DeleteVehicleRequestDict
from .delete_vehicle_response import DeleteVehicleResponse, DeleteVehicleResponseDict
from .disassociate_vehicle_fleet_request import DisassociateVehicleFleetRequest, DisassociateVehicleFleetRequestDict
from .fleet_summary import FleetSummary, FleetSummaryDict
from .formatted_vss import FormattedVss, FormattedVssDict
from .get_campaign_request import GetCampaignRequest, GetCampaignRequestDict
from .get_campaign_response import GetCampaignResponse, GetCampaignResponseDict
from .get_decoder_manifest_request import GetDecoderManifestRequest, GetDecoderManifestRequestDict
from .get_decoder_manifest_response import GetDecoderManifestResponse, GetDecoderManifestResponseDict
from .get_encryption_configuration_response import (
    GetEncryptionConfigurationResponse,
    GetEncryptionConfigurationResponseDict,
)
from .get_fleet_request import GetFleetRequest, GetFleetRequestDict
from .get_fleet_response import GetFleetResponse, GetFleetResponseDict
from .get_logging_options_response import GetLoggingOptionsResponse, GetLoggingOptionsResponseDict
from .get_model_manifest_request import GetModelManifestRequest, GetModelManifestRequestDict
from .get_model_manifest_response import GetModelManifestResponse, GetModelManifestResponseDict
from .get_register_account_status_response import GetRegisterAccountStatusResponse, GetRegisterAccountStatusResponseDict
from .get_signal_catalog_request import GetSignalCatalogRequest, GetSignalCatalogRequestDict
from .get_signal_catalog_response import GetSignalCatalogResponse, GetSignalCatalogResponseDict
from .get_state_template_request import GetStateTemplateRequest, GetStateTemplateRequestDict
from .get_state_template_response import GetStateTemplateResponse, GetStateTemplateResponseDict
from .get_vehicle_request import GetVehicleRequest, GetVehicleRequestDict
from .get_vehicle_response import GetVehicleResponse, GetVehicleResponseDict
from .get_vehicle_status_request import GetVehicleStatusRequest, GetVehicleStatusRequestDict
from .get_vehicle_status_response import GetVehicleStatusResponse, GetVehicleStatusResponseDict
from .iam_registration_response import IamRegistrationResponse, IamRegistrationResponseDict
from .iam_resources import IamResources, IamResourcesDict
from .import_decoder_manifest_request import ImportDecoderManifestRequest, ImportDecoderManifestRequestDict
from .import_decoder_manifest_response import ImportDecoderManifestResponse, ImportDecoderManifestResponseDict
from .import_signal_catalog_request import ImportSignalCatalogRequest, ImportSignalCatalogRequestDict
from .import_signal_catalog_response import ImportSignalCatalogResponse, ImportSignalCatalogResponseDict
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .internal_server_exception_error import InternalServerExceptionError, InternalServerExceptionErrorDict
from .invalid_network_interface import InvalidNetworkInterface, InvalidNetworkInterfaceDict
from .invalid_node_exception import InvalidNodeException, InvalidNodeExceptionDict
from .invalid_node_exception_error import InvalidNodeExceptionError, InvalidNodeExceptionErrorDict
from .invalid_signal import InvalidSignal, InvalidSignalDict
from .invalid_signal_decoder import InvalidSignalDecoder, InvalidSignalDecoderDict
from .invalid_signals_exception import InvalidSignalsException, InvalidSignalsExceptionDict
from .invalid_signals_exception_error import InvalidSignalsExceptionError, InvalidSignalsExceptionErrorDict
from .limit_exceeded_exception import LimitExceededException, LimitExceededExceptionDict
from .limit_exceeded_exception_error import LimitExceededExceptionError, LimitExceededExceptionErrorDict
from .list_campaigns_request import ListCampaignsRequest, ListCampaignsRequestDict
from .list_campaigns_response import ListCampaignsResponse, ListCampaignsResponseDict
from .list_decoder_manifest_network_interfaces_request import (
    ListDecoderManifestNetworkInterfacesRequest,
    ListDecoderManifestNetworkInterfacesRequestDict,
)
from .list_decoder_manifest_network_interfaces_response import (
    ListDecoderManifestNetworkInterfacesResponse,
    ListDecoderManifestNetworkInterfacesResponseDict,
)
from .list_decoder_manifest_signals_request import (
    ListDecoderManifestSignalsRequest,
    ListDecoderManifestSignalsRequestDict,
)
from .list_decoder_manifest_signals_response import (
    ListDecoderManifestSignalsResponse,
    ListDecoderManifestSignalsResponseDict,
)
from .list_decoder_manifests_request import ListDecoderManifestsRequest, ListDecoderManifestsRequestDict
from .list_decoder_manifests_response import ListDecoderManifestsResponse, ListDecoderManifestsResponseDict
from .list_fleets_for_vehicle_request import ListFleetsForVehicleRequest, ListFleetsForVehicleRequestDict
from .list_fleets_for_vehicle_response import ListFleetsForVehicleResponse, ListFleetsForVehicleResponseDict
from .list_fleets_request import ListFleetsRequest, ListFleetsRequestDict
from .list_fleets_response import ListFleetsResponse, ListFleetsResponseDict
from .list_model_manifest_nodes_request import ListModelManifestNodesRequest, ListModelManifestNodesRequestDict
from .list_model_manifest_nodes_response import ListModelManifestNodesResponse, ListModelManifestNodesResponseDict
from .list_model_manifests_request import ListModelManifestsRequest, ListModelManifestsRequestDict
from .list_model_manifests_response import ListModelManifestsResponse, ListModelManifestsResponseDict
from .list_signal_catalog_nodes_request import ListSignalCatalogNodesRequest, ListSignalCatalogNodesRequestDict
from .list_signal_catalog_nodes_response import ListSignalCatalogNodesResponse, ListSignalCatalogNodesResponseDict
from .list_signal_catalogs_request import ListSignalCatalogsRequest, ListSignalCatalogsRequestDict
from .list_signal_catalogs_response import ListSignalCatalogsResponse, ListSignalCatalogsResponseDict
from .list_state_templates_request import ListStateTemplatesRequest, ListStateTemplatesRequestDict
from .list_state_templates_response import ListStateTemplatesResponse, ListStateTemplatesResponseDict
from .list_tags_for_resource_request import ListTagsForResourceRequest, ListTagsForResourceRequestDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .list_vehicles_in_fleet_request import ListVehiclesInFleetRequest, ListVehiclesInFleetRequestDict
from .list_vehicles_in_fleet_response import ListVehiclesInFleetResponse, ListVehiclesInFleetResponseDict
from .list_vehicles_request import ListVehiclesRequest, ListVehiclesRequestDict
from .list_vehicles_response import ListVehiclesResponse, ListVehiclesResponseDict
from .message_signal import MessageSignal, MessageSignalDict
from .model_manifest_summary import ModelManifestSummary, ModelManifestSummaryDict
from .mqtt_topic_config import MqttTopicConfig, MqttTopicConfigDict
from .network_file_definition import NetworkFileDefinition, NetworkFileDefinitionDict
from .network_interface import NetworkInterface, NetworkInterfaceDict
from .node import Node, NodeDict
from .node_counts import NodeCounts, NodeCountsDict
from .obd_interface import ObdInterface, ObdInterfaceDict
from .obd_signal import ObdSignal, ObdSignalDict
from .periodic_state_template_update_strategy import (
    PeriodicStateTemplateUpdateStrategy,
    PeriodicStateTemplateUpdateStrategyDict,
)
from .primitive_message_definition import PrimitiveMessageDefinition, PrimitiveMessageDefinitionDict
from .put_encryption_configuration_request import (
    PutEncryptionConfigurationRequest,
    PutEncryptionConfigurationRequestDict,
)
from .put_encryption_configuration_response import (
    PutEncryptionConfigurationResponse,
    PutEncryptionConfigurationResponseDict,
)
from .put_logging_options_request import PutLoggingOptionsRequest, PutLoggingOptionsRequestDict
from .register_account_request import RegisterAccountRequest, RegisterAccountRequestDict
from .register_account_response import RegisterAccountResponse, RegisterAccountResponseDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .ros2_primitive_message_definition import Ros2PrimitiveMessageDefinition, Ros2PrimitiveMessageDefinitionDict
from .s3_config import S3Config, S3ConfigDict
from .sensor import Sensor, SensorDict
from .signal_catalog_summary import SignalCatalogSummary, SignalCatalogSummaryDict
from .signal_decoder import SignalDecoder, SignalDecoderDict
from .signal_fetch_config import SignalFetchConfig, SignalFetchConfigDict
from .signal_fetch_information import SignalFetchInformation, SignalFetchInformationDict
from .signal_information import SignalInformation, SignalInformationDict
from .state_template_association import StateTemplateAssociation, StateTemplateAssociationDict
from .state_template_summary import StateTemplateSummary, StateTemplateSummaryDict
from .state_template_update_strategy import StateTemplateUpdateStrategy, StateTemplateUpdateStrategyDict
from .storage_maximum_size import StorageMaximumSize, StorageMaximumSizeDict
from .storage_minimum_time_to_live import StorageMinimumTimeToLive, StorageMinimumTimeToLiveDict
from .structured_message import StructuredMessage, StructuredMessageDict
from .structured_message_field_name_and_data_type_pair import (
    StructuredMessageFieldNameAndDataTypePair,
    StructuredMessageFieldNameAndDataTypePairDict,
)
from .structured_message_list_definition import StructuredMessageListDefinition, StructuredMessageListDefinitionDict
from .tag_model import TagModel, TagModelDict
from .tag_resource_request import TagResourceRequest, TagResourceRequestDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .throttling_exception_error import ThrottlingExceptionError, ThrottlingExceptionErrorDict
from .time_based_collection_scheme import TimeBasedCollectionScheme, TimeBasedCollectionSchemeDict
from .time_based_signal_fetch_config import TimeBasedSignalFetchConfig, TimeBasedSignalFetchConfigDict
from .time_period import TimePeriod, TimePeriodDict
from .timestream_config import TimestreamConfig, TimestreamConfigDict
from .timestream_registration_response import TimestreamRegistrationResponse, TimestreamRegistrationResponseDict
from .timestream_resources import TimestreamResources, TimestreamResourcesDict
from .untag_resource_request import UntagResourceRequest, UntagResourceRequestDict
from .update_campaign_request import UpdateCampaignRequest, UpdateCampaignRequestDict
from .update_campaign_response import UpdateCampaignResponse, UpdateCampaignResponseDict
from .update_decoder_manifest_request import UpdateDecoderManifestRequest, UpdateDecoderManifestRequestDict
from .update_decoder_manifest_response import UpdateDecoderManifestResponse, UpdateDecoderManifestResponseDict
from .update_fleet_request import UpdateFleetRequest, UpdateFleetRequestDict
from .update_fleet_response import UpdateFleetResponse, UpdateFleetResponseDict
from .update_model_manifest_request import UpdateModelManifestRequest, UpdateModelManifestRequestDict
from .update_model_manifest_response import UpdateModelManifestResponse, UpdateModelManifestResponseDict
from .update_signal_catalog_request import UpdateSignalCatalogRequest, UpdateSignalCatalogRequestDict
from .update_signal_catalog_response import UpdateSignalCatalogResponse, UpdateSignalCatalogResponseDict
from .update_state_template_request import UpdateStateTemplateRequest, UpdateStateTemplateRequestDict
from .update_state_template_response import UpdateStateTemplateResponse, UpdateStateTemplateResponseDict
from .update_vehicle_error import UpdateVehicleError, UpdateVehicleErrorDict
from .update_vehicle_request import UpdateVehicleRequest, UpdateVehicleRequestDict
from .update_vehicle_request_item import UpdateVehicleRequestItem, UpdateVehicleRequestItemDict
from .update_vehicle_response import UpdateVehicleResponse, UpdateVehicleResponseDict
from .update_vehicle_response_item import UpdateVehicleResponseItem, UpdateVehicleResponseItemDict
from .validation_exception import ValidationException, ValidationExceptionDict
from .validation_exception_error import ValidationExceptionError, ValidationExceptionErrorDict
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict
from .vehicle_middleware import VehicleMiddleware, VehicleMiddlewareDict
from .vehicle_status import VehicleStatus, VehicleStatusDict
from .vehicle_summary import VehicleSummary, VehicleSummaryDict

__all__ = [
    "enums",
    "AccessDeniedException",
    "AccessDeniedExceptionDict",
    "AccessDeniedExceptionError",
    "AccessDeniedExceptionErrorDict",
    "Actuator",
    "ActuatorDict",
    "AssociateVehicleFleetRequest",
    "AssociateVehicleFleetRequestDict",
    "Attribute",
    "AttributeDict",
    "BatchCreateVehicleRequest",
    "BatchCreateVehicleRequestDict",
    "BatchCreateVehicleResponse",
    "BatchCreateVehicleResponseDict",
    "BatchUpdateVehicleRequest",
    "BatchUpdateVehicleRequestDict",
    "BatchUpdateVehicleResponse",
    "BatchUpdateVehicleResponseDict",
    "Branch",
    "BranchDict",
    "CampaignSummary",
    "CampaignSummaryDict",
    "CanDbcDefinition",
    "CanDbcDefinitionDict",
    "CanInterface",
    "CanInterfaceDict",
    "CanSignal",
    "CanSignalDict",
    "CloudWatchLogDeliveryOptions",
    "CloudWatchLogDeliveryOptionsDict",
    "CollectionScheme",
    "CollectionSchemeDict",
    "ConditionBasedCollectionScheme",
    "ConditionBasedCollectionSchemeDict",
    "ConditionBasedSignalFetchConfig",
    "ConditionBasedSignalFetchConfigDict",
    "ConflictException",
    "ConflictExceptionDict",
    "ConflictExceptionError",
    "ConflictExceptionErrorDict",
    "CreateCampaignRequest",
    "CreateCampaignRequestDict",
    "CreateCampaignResponse",
    "CreateCampaignResponseDict",
    "CreateDecoderManifestRequest",
    "CreateDecoderManifestRequestDict",
    "CreateDecoderManifestResponse",
    "CreateDecoderManifestResponseDict",
    "CreateFleetRequest",
    "CreateFleetRequestDict",
    "CreateFleetResponse",
    "CreateFleetResponseDict",
    "CreateModelManifestRequest",
    "CreateModelManifestRequestDict",
    "CreateModelManifestResponse",
    "CreateModelManifestResponseDict",
    "CreateSignalCatalogRequest",
    "CreateSignalCatalogRequestDict",
    "CreateSignalCatalogResponse",
    "CreateSignalCatalogResponseDict",
    "CreateStateTemplateRequest",
    "CreateStateTemplateRequestDict",
    "CreateStateTemplateResponse",
    "CreateStateTemplateResponseDict",
    "CreateVehicleError",
    "CreateVehicleErrorDict",
    "CreateVehicleRequest",
    "CreateVehicleRequestDict",
    "CreateVehicleRequestItem",
    "CreateVehicleRequestItemDict",
    "CreateVehicleResponse",
    "CreateVehicleResponseDict",
    "CreateVehicleResponseItem",
    "CreateVehicleResponseItemDict",
    "CustomDecodingInterface",
    "CustomDecodingInterfaceDict",
    "CustomDecodingSignal",
    "CustomDecodingSignalDict",
    "CustomProperty",
    "CustomPropertyDict",
    "CustomStruct",
    "CustomStructDict",
    "DataDestinationConfig",
    "DataDestinationConfigDict",
    "DataPartition",
    "DataPartitionDict",
    "DataPartitionStorageOptions",
    "DataPartitionStorageOptionsDict",
    "DataPartitionUploadOptions",
    "DataPartitionUploadOptionsDict",
    "DecoderManifestSummary",
    "DecoderManifestSummaryDict",
    "DecoderManifestValidationException",
    "DecoderManifestValidationExceptionDict",
    "DecoderManifestValidationExceptionError",
    "DecoderManifestValidationExceptionErrorDict",
    "DeleteCampaignRequest",
    "DeleteCampaignRequestDict",
    "DeleteCampaignResponse",
    "DeleteCampaignResponseDict",
    "DeleteDecoderManifestRequest",
    "DeleteDecoderManifestRequestDict",
    "DeleteDecoderManifestResponse",
    "DeleteDecoderManifestResponseDict",
    "DeleteFleetRequest",
    "DeleteFleetRequestDict",
    "DeleteFleetResponse",
    "DeleteFleetResponseDict",
    "DeleteModelManifestRequest",
    "DeleteModelManifestRequestDict",
    "DeleteModelManifestResponse",
    "DeleteModelManifestResponseDict",
    "DeleteSignalCatalogRequest",
    "DeleteSignalCatalogRequestDict",
    "DeleteSignalCatalogResponse",
    "DeleteSignalCatalogResponseDict",
    "DeleteStateTemplateRequest",
    "DeleteStateTemplateRequestDict",
    "DeleteStateTemplateResponse",
    "DeleteStateTemplateResponseDict",
    "DeleteVehicleRequest",
    "DeleteVehicleRequestDict",
    "DeleteVehicleResponse",
    "DeleteVehicleResponseDict",
    "DisassociateVehicleFleetRequest",
    "DisassociateVehicleFleetRequestDict",
    "FleetSummary",
    "FleetSummaryDict",
    "FormattedVss",
    "FormattedVssDict",
    "GetCampaignRequest",
    "GetCampaignRequestDict",
    "GetCampaignResponse",
    "GetCampaignResponseDict",
    "GetDecoderManifestRequest",
    "GetDecoderManifestRequestDict",
    "GetDecoderManifestResponse",
    "GetDecoderManifestResponseDict",
    "GetEncryptionConfigurationResponse",
    "GetEncryptionConfigurationResponseDict",
    "GetFleetRequest",
    "GetFleetRequestDict",
    "GetFleetResponse",
    "GetFleetResponseDict",
    "GetLoggingOptionsResponse",
    "GetLoggingOptionsResponseDict",
    "GetModelManifestRequest",
    "GetModelManifestRequestDict",
    "GetModelManifestResponse",
    "GetModelManifestResponseDict",
    "GetRegisterAccountStatusResponse",
    "GetRegisterAccountStatusResponseDict",
    "GetSignalCatalogRequest",
    "GetSignalCatalogRequestDict",
    "GetSignalCatalogResponse",
    "GetSignalCatalogResponseDict",
    "GetStateTemplateRequest",
    "GetStateTemplateRequestDict",
    "GetStateTemplateResponse",
    "GetStateTemplateResponseDict",
    "GetVehicleRequest",
    "GetVehicleRequestDict",
    "GetVehicleResponse",
    "GetVehicleResponseDict",
    "GetVehicleStatusRequest",
    "GetVehicleStatusRequestDict",
    "GetVehicleStatusResponse",
    "GetVehicleStatusResponseDict",
    "IamRegistrationResponse",
    "IamRegistrationResponseDict",
    "IamResources",
    "IamResourcesDict",
    "ImportDecoderManifestRequest",
    "ImportDecoderManifestRequestDict",
    "ImportDecoderManifestResponse",
    "ImportDecoderManifestResponseDict",
    "ImportSignalCatalogRequest",
    "ImportSignalCatalogRequestDict",
    "ImportSignalCatalogResponse",
    "ImportSignalCatalogResponseDict",
    "InternalServerException",
    "InternalServerExceptionDict",
    "InternalServerExceptionError",
    "InternalServerExceptionErrorDict",
    "InvalidNetworkInterface",
    "InvalidNetworkInterfaceDict",
    "InvalidNodeException",
    "InvalidNodeExceptionDict",
    "InvalidNodeExceptionError",
    "InvalidNodeExceptionErrorDict",
    "InvalidSignal",
    "InvalidSignalDecoder",
    "InvalidSignalDecoderDict",
    "InvalidSignalDict",
    "InvalidSignalsException",
    "InvalidSignalsExceptionDict",
    "InvalidSignalsExceptionError",
    "InvalidSignalsExceptionErrorDict",
    "LimitExceededException",
    "LimitExceededExceptionDict",
    "LimitExceededExceptionError",
    "LimitExceededExceptionErrorDict",
    "ListCampaignsRequest",
    "ListCampaignsRequestDict",
    "ListCampaignsResponse",
    "ListCampaignsResponseDict",
    "ListDecoderManifestNetworkInterfacesRequest",
    "ListDecoderManifestNetworkInterfacesRequestDict",
    "ListDecoderManifestNetworkInterfacesResponse",
    "ListDecoderManifestNetworkInterfacesResponseDict",
    "ListDecoderManifestSignalsRequest",
    "ListDecoderManifestSignalsRequestDict",
    "ListDecoderManifestSignalsResponse",
    "ListDecoderManifestSignalsResponseDict",
    "ListDecoderManifestsRequest",
    "ListDecoderManifestsRequestDict",
    "ListDecoderManifestsResponse",
    "ListDecoderManifestsResponseDict",
    "ListFleetsForVehicleRequest",
    "ListFleetsForVehicleRequestDict",
    "ListFleetsForVehicleResponse",
    "ListFleetsForVehicleResponseDict",
    "ListFleetsRequest",
    "ListFleetsRequestDict",
    "ListFleetsResponse",
    "ListFleetsResponseDict",
    "ListModelManifestNodesRequest",
    "ListModelManifestNodesRequestDict",
    "ListModelManifestNodesResponse",
    "ListModelManifestNodesResponseDict",
    "ListModelManifestsRequest",
    "ListModelManifestsRequestDict",
    "ListModelManifestsResponse",
    "ListModelManifestsResponseDict",
    "ListSignalCatalogNodesRequest",
    "ListSignalCatalogNodesRequestDict",
    "ListSignalCatalogNodesResponse",
    "ListSignalCatalogNodesResponseDict",
    "ListSignalCatalogsRequest",
    "ListSignalCatalogsRequestDict",
    "ListSignalCatalogsResponse",
    "ListSignalCatalogsResponseDict",
    "ListStateTemplatesRequest",
    "ListStateTemplatesRequestDict",
    "ListStateTemplatesResponse",
    "ListStateTemplatesResponseDict",
    "ListTagsForResourceRequest",
    "ListTagsForResourceRequestDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "ListVehiclesInFleetRequest",
    "ListVehiclesInFleetRequestDict",
    "ListVehiclesInFleetResponse",
    "ListVehiclesInFleetResponseDict",
    "ListVehiclesRequest",
    "ListVehiclesRequestDict",
    "ListVehiclesResponse",
    "ListVehiclesResponseDict",
    "MessageSignal",
    "MessageSignalDict",
    "ModelManifestSummary",
    "ModelManifestSummaryDict",
    "MqttTopicConfig",
    "MqttTopicConfigDict",
    "NetworkFileDefinition",
    "NetworkFileDefinitionDict",
    "NetworkInterface",
    "NetworkInterfaceDict",
    "Node",
    "NodeCounts",
    "NodeCountsDict",
    "NodeDict",
    "ObdInterface",
    "ObdInterfaceDict",
    "ObdSignal",
    "ObdSignalDict",
    "PeriodicStateTemplateUpdateStrategy",
    "PeriodicStateTemplateUpdateStrategyDict",
    "PrimitiveMessageDefinition",
    "PrimitiveMessageDefinitionDict",
    "PutEncryptionConfigurationRequest",
    "PutEncryptionConfigurationRequestDict",
    "PutEncryptionConfigurationResponse",
    "PutEncryptionConfigurationResponseDict",
    "PutLoggingOptionsRequest",
    "PutLoggingOptionsRequestDict",
    "RegisterAccountRequest",
    "RegisterAccountRequestDict",
    "RegisterAccountResponse",
    "RegisterAccountResponseDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "Ros2PrimitiveMessageDefinition",
    "Ros2PrimitiveMessageDefinitionDict",
    "S3Config",
    "S3ConfigDict",
    "Sensor",
    "SensorDict",
    "SignalCatalogSummary",
    "SignalCatalogSummaryDict",
    "SignalDecoder",
    "SignalDecoderDict",
    "SignalFetchConfig",
    "SignalFetchConfigDict",
    "SignalFetchInformation",
    "SignalFetchInformationDict",
    "SignalInformation",
    "SignalInformationDict",
    "StateTemplateAssociation",
    "StateTemplateAssociationDict",
    "StateTemplateSummary",
    "StateTemplateSummaryDict",
    "StateTemplateUpdateStrategy",
    "StateTemplateUpdateStrategyDict",
    "StorageMaximumSize",
    "StorageMaximumSizeDict",
    "StorageMinimumTimeToLive",
    "StorageMinimumTimeToLiveDict",
    "StructuredMessage",
    "StructuredMessageDict",
    "StructuredMessageFieldNameAndDataTypePair",
    "StructuredMessageFieldNameAndDataTypePairDict",
    "StructuredMessageListDefinition",
    "StructuredMessageListDefinitionDict",
    "TagModel",
    "TagModelDict",
    "TagResourceRequest",
    "TagResourceRequestDict",
    "ThrottlingException",
    "ThrottlingExceptionDict",
    "ThrottlingExceptionError",
    "ThrottlingExceptionErrorDict",
    "TimeBasedCollectionScheme",
    "TimeBasedCollectionSchemeDict",
    "TimeBasedSignalFetchConfig",
    "TimeBasedSignalFetchConfigDict",
    "TimePeriod",
    "TimePeriodDict",
    "TimestreamConfig",
    "TimestreamConfigDict",
    "TimestreamRegistrationResponse",
    "TimestreamRegistrationResponseDict",
    "TimestreamResources",
    "TimestreamResourcesDict",
    "UntagResourceRequest",
    "UntagResourceRequestDict",
    "UpdateCampaignRequest",
    "UpdateCampaignRequestDict",
    "UpdateCampaignResponse",
    "UpdateCampaignResponseDict",
    "UpdateDecoderManifestRequest",
    "UpdateDecoderManifestRequestDict",
    "UpdateDecoderManifestResponse",
    "UpdateDecoderManifestResponseDict",
    "UpdateFleetRequest",
    "UpdateFleetRequestDict",
    "UpdateFleetResponse",
    "UpdateFleetResponseDict",
    "UpdateModelManifestRequest",
    "UpdateModelManifestRequestDict",
    "UpdateModelManifestResponse",
    "UpdateModelManifestResponseDict",
    "UpdateSignalCatalogRequest",
    "UpdateSignalCatalogRequestDict",
    "UpdateSignalCatalogResponse",
    "UpdateSignalCatalogResponseDict",
    "UpdateStateTemplateRequest",
    "UpdateStateTemplateRequestDict",
    "UpdateStateTemplateResponse",
    "UpdateStateTemplateResponseDict",
    "UpdateVehicleError",
    "UpdateVehicleErrorDict",
    "UpdateVehicleRequest",
    "UpdateVehicleRequestDict",
    "UpdateVehicleRequestItem",
    "UpdateVehicleRequestItemDict",
    "UpdateVehicleResponse",
    "UpdateVehicleResponseDict",
    "UpdateVehicleResponseItem",
    "UpdateVehicleResponseItemDict",
    "ValidationException",
    "ValidationExceptionDict",
    "ValidationExceptionError",
    "ValidationExceptionErrorDict",
    "ValidationExceptionField",
    "ValidationExceptionFieldDict",
    "VehicleMiddleware",
    "VehicleMiddlewareDict",
    "VehicleStatus",
    "VehicleStatusDict",
    "VehicleSummary",
    "VehicleSummaryDict",
]

CreateDecoderManifestRequest.model_rebuild()
ListDecoderManifestSignalsResponse.model_rebuild()
MessageSignal.model_rebuild()
SignalDecoder.model_rebuild()
StructuredMessage.model_rebuild()
StructuredMessageFieldNameAndDataTypePair.model_rebuild()
StructuredMessageListDefinition.model_rebuild()
UpdateDecoderManifestRequest.model_rebuild()
