from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetFleetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetFleetError:
    def map(self, status_code: int, content: bytes) -> GetFleetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_fleet_error_mapper: Final[ErrorMapper[GetFleetErrorBody]] = _GetFleetError()
