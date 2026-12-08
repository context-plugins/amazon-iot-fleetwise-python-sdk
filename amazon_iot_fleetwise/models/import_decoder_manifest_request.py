from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .network_file_definition import NetworkFileDefinition, NetworkFileDefinitionDict


class ImportDecoderManifestRequest(SdkBaseModel):
    name: str
    """The name of the decoder manifest to import."""

    network_file_definitions: list[NetworkFileDefinition] = Field(alias="networkFileDefinitions")
    """The file to load into an Amazon Web Services account."""


class ImportDecoderManifestRequestDict(TypedDict):
    name: str
    network_file_definitions: list[NetworkFileDefinitionDict]
