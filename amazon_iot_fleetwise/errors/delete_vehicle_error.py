from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteVehicleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteVehicleError:
    def map(self, status_code: int, content: bytes) -> DeleteVehicleErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_vehicle_error_mapper: Final[ErrorMapper[DeleteVehicleErrorBody]] = _DeleteVehicleError()
