from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListVehiclesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListVehiclesError:
    def map(self, status_code: int, content: bytes) -> ListVehiclesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_vehicles_error_mapper: Final[ErrorMapper[ListVehiclesErrorBody]] = _ListVehiclesError()
