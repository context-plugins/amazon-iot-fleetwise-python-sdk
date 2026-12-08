from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateVehicleFleetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateVehicleFleetError:
    def map(self, status_code: int, content: bytes) -> AssociateVehicleFleetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_vehicle_fleet_error_mapper: Final[ErrorMapper[AssociateVehicleFleetErrorBody]] = _AssociateVehicleFleetError()
