from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateVehicleFleetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateVehicleFleetError:
    def map(self, status_code: int, content: bytes) -> DisassociateVehicleFleetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_vehicle_fleet_error_mapper: Final[
    ErrorMapper[DisassociateVehicleFleetErrorBody]
] = _DisassociateVehicleFleetError()
