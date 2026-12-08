from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDecoderManifestsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDecoderManifestsError:
    def map(self, status_code: int, content: bytes) -> ListDecoderManifestsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_decoder_manifests_error_mapper: Final[ErrorMapper[ListDecoderManifestsErrorBody]] = _ListDecoderManifestsError()
