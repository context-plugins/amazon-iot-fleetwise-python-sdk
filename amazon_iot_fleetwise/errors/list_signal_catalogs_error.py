from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSignalCatalogsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSignalCatalogsError:
    def map(self, status_code: int, content: bytes) -> ListSignalCatalogsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_signal_catalogs_error_mapper: Final[ErrorMapper[ListSignalCatalogsErrorBody]] = _ListSignalCatalogsError()
