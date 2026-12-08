from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchCreateVehicleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchCreateVehicleError:
    def map(self, status_code: int, content: bytes) -> BatchCreateVehicleErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_create_vehicle_error_mapper: Final[ErrorMapper[BatchCreateVehicleErrorBody]] = _BatchCreateVehicleError()
