from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListFleetsForVehicleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListFleetsForVehicleError:
    def map(self, status_code: int, content: bytes) -> ListFleetsForVehicleErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_fleets_for_vehicle_error_mapper: Final[ErrorMapper[ListFleetsForVehicleErrorBody]] = _ListFleetsForVehicleError()
