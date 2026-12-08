from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateSignalCatalogErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateSignalCatalogError:
    def map(self, status_code: int, content: bytes) -> CreateSignalCatalogErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_signal_catalog_error_mapper: Final[ErrorMapper[CreateSignalCatalogErrorBody]] = _CreateSignalCatalogError()
