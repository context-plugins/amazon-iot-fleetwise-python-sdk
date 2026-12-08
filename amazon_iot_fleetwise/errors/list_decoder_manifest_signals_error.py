from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDecoderManifestSignalsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDecoderManifestSignalsError:
    def map(self, status_code: int, content: bytes) -> ListDecoderManifestSignalsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_decoder_manifest_signals_error_mapper: Final[
    ErrorMapper[ListDecoderManifestSignalsErrorBody]
] = _ListDecoderManifestSignalsError()
