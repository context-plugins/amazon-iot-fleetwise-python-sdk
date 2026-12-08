from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cloud_watch_log_delivery_options import CloudWatchLogDeliveryOptions, CloudWatchLogDeliveryOptionsDict


class GetLoggingOptionsResponse(SdkBaseModel):
    cloud_watch_log_delivery: CloudWatchLogDeliveryOptions = Field(alias="cloudWatchLogDelivery")


class GetLoggingOptionsResponseDict(TypedDict):
    cloud_watch_log_delivery: CloudWatchLogDeliveryOptionsDict
