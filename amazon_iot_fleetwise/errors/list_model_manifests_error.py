from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListModelManifestsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListModelManifestsError:
    def map(self, status_code: int, content: bytes) -> ListModelManifestsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_model_manifests_error_mapper: Final[ErrorMapper[ListModelManifestsErrorBody]] = _ListModelManifestsError()
