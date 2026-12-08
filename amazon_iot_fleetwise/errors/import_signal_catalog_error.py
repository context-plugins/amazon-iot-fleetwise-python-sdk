from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ImportSignalCatalogErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ImportSignalCatalogError:
    def map(self, status_code: int, content: bytes) -> ImportSignalCatalogErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


import_signal_catalog_error_mapper: Final[ErrorMapper[ImportSignalCatalogErrorBody]] = _ImportSignalCatalogError()
