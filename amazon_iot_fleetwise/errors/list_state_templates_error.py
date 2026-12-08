from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListStateTemplatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListStateTemplatesError:
    def map(self, status_code: int, content: bytes) -> ListStateTemplatesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_state_templates_error_mapper: Final[ErrorMapper[ListStateTemplatesErrorBody]] = _ListStateTemplatesError()
