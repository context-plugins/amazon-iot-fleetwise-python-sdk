from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLoggingOptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLoggingOptionsError:
    def map(self, status_code: int, content: bytes) -> GetLoggingOptionsErrorBody:
        match status_code:
            case 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_logging_options_error_mapper: Final[ErrorMapper[GetLoggingOptionsErrorBody]] = _GetLoggingOptionsError()
