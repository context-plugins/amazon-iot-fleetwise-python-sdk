from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListCampaignsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListCampaignsError:
    def map(self, status_code: int, content: bytes) -> ListCampaignsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_campaigns_error_mapper: Final[ErrorMapper[ListCampaignsErrorBody]] = _ListCampaignsError()
