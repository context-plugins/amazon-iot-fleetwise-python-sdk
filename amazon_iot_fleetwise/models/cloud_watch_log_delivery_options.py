from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_type import LogTypeOrStr


class CloudWatchLogDeliveryOptions(SdkBaseModel):
    log_type: LogTypeOrStr = Field(alias="logType")
    """The type of log to send data to Amazon CloudWatch Logs."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The Amazon CloudWatch Logs group the operation sends data to."""


class CloudWatchLogDeliveryOptionsDict(TypedDict):
    log_type: LogTypeOrStr
    log_group_name: NotRequired[str]
