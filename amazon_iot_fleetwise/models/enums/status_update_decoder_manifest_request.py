from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateDecoderManifestRequest(str, Enum):
    """The state of the decoder manifest. If the status is ACTIVE, the decoder manifest can't be edited. If the status
    is DRAFT, you can edit the decoder manifest."""

    ACTIVE = "ACTIVE"
    DRAFT = "DRAFT"
    INVALID = "INVALID"
    VALIDATING = "VALIDATING"

    __str__ = str.__str__


StatusUpdateDecoderManifestRequestOrStr: TypeAlias = Annotated[
    StatusUpdateDecoderManifestRequest | str, open_enum_validator(StatusUpdateDecoderManifestRequest)
]
