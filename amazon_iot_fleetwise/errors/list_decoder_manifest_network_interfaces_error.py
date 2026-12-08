from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDecoderManifestNetworkInterfacesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDecoderManifestNetworkInterfacesError:
    def map(self, status_code: int, content: bytes) -> ListDecoderManifestNetworkInterfacesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_decoder_manifest_network_interfaces_error_mapper: Final[
    ErrorMapper[ListDecoderManifestNetworkInterfacesErrorBody]
] = _ListDecoderManifestNetworkInterfacesError()
