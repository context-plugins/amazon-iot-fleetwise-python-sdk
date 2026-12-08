from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteStateTemplateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteStateTemplateError:
    def map(self, status_code: int, content: bytes) -> DeleteStateTemplateErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_state_template_error_mapper: Final[ErrorMapper[DeleteStateTemplateErrorBody]] = _DeleteStateTemplateError()
