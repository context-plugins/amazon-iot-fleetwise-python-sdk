from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str
    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """The quota identifier of the applied throttling rules for this request."""

    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """The code for the service that couldn't be completed due to throttling."""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The number of seconds to wait before retrying the command."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
    quota_code: NotRequired[str]
    service_code: NotRequired[str]
    retry_after_seconds: NotRequired[int]
