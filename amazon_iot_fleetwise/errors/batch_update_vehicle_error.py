from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchUpdateVehicleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchUpdateVehicleError:
    def map(self, status_code: int, content: bytes) -> BatchUpdateVehicleErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_update_vehicle_error_mapper: Final[ErrorMapper[BatchUpdateVehicleErrorBody]] = _BatchUpdateVehicleError()
