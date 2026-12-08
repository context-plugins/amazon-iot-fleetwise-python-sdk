from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompressionGetCampaignResponse(str, Enum):
    """Whether to compress signals before transmitting data to Amazon Web Services IoT FleetWise. If OFF is specified,
    the signals aren't compressed. If it's not specified, SNAPPY is used."""

    OFF = "OFF"
    SNAPPY = "SNAPPY"

    __str__ = str.__str__


CompressionGetCampaignResponseOrStr: TypeAlias = Annotated[
    CompressionGetCampaignResponse | str, open_enum_validator(CompressionGetCampaignResponse)
]
