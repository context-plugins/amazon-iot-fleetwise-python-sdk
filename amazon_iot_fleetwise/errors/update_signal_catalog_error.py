from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateSignalCatalogErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateSignalCatalogError:
    def map(self, status_code: int, content: bytes) -> UpdateSignalCatalogErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_signal_catalog_error_mapper: Final[ErrorMapper[UpdateSignalCatalogErrorBody]] = _UpdateSignalCatalogError()
