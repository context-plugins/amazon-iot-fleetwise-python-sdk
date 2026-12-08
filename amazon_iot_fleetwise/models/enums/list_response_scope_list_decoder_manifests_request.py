from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ListResponseScopeListDecoderManifestsRequest(str, Enum):
    """When you set the listResponseScope parameter to METADATA_ONLY, the list response includes: decoder manifest name,
    Amazon Resource Name (ARN), creation time, and last modification time."""

    METADATA_ONLY = "METADATA_ONLY"

    __str__ = str.__str__


ListResponseScopeListDecoderManifestsRequestOrStr: TypeAlias = Annotated[
    ListResponseScopeListDecoderManifestsRequest | str,
    open_enum_validator(ListResponseScopeListDecoderManifestsRequest),
]
