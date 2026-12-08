from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetModelManifestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetModelManifestError:
    def map(self, status_code: int, content: bytes) -> GetModelManifestErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_model_manifest_error_mapper: Final[ErrorMapper[GetModelManifestErrorBody]] = _GetModelManifestError()
