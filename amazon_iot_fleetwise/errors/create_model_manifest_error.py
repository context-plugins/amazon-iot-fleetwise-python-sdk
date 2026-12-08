from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateModelManifestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateModelManifestError:
    def map(self, status_code: int, content: bytes) -> CreateModelManifestErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_model_manifest_error_mapper: Final[ErrorMapper[CreateModelManifestErrorBody]] = _CreateModelManifestError()
