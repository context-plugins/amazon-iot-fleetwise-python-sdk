from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListVehiclesInFleetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListVehiclesInFleetError:
    def map(self, status_code: int, content: bytes) -> ListVehiclesInFleetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_vehicles_in_fleet_error_mapper: Final[ErrorMapper[ListVehiclesInFleetErrorBody]] = _ListVehiclesInFleetError()
