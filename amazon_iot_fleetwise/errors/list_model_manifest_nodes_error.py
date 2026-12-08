from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListModelManifestNodesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListModelManifestNodesError:
    def map(self, status_code: int, content: bytes) -> ListModelManifestNodesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_model_manifest_nodes_error_mapper: Final[
    ErrorMapper[ListModelManifestNodesErrorBody]
] = _ListModelManifestNodesError()
