from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutLoggingOptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutLoggingOptionsError:
    def map(self, status_code: int, content: bytes) -> PutLoggingOptionsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_logging_options_error_mapper: Final[ErrorMapper[PutLoggingOptionsErrorBody]] = _PutLoggingOptionsError()
