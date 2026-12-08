from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDecoderManifestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDecoderManifestError:
    def map(self, status_code: int, content: bytes) -> DeleteDecoderManifestErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_decoder_manifest_error_mapper: Final[ErrorMapper[DeleteDecoderManifestErrorBody]] = _DeleteDecoderManifestError()
