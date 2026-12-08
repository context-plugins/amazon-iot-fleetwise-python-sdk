from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Compression(str, Enum):
    """Determines whether to compress signals before transmitting data to Amazon Web Services IoT FleetWise. If you
    don't want to compress the signals, use OFF. If it's not specified, SNAPPY is used. Default: SNAPPY"""

    OFF = "OFF"
    SNAPPY = "SNAPPY"

    __str__ = str.__str__


CompressionOrStr: TypeAlias = Annotated[Compression | str, open_enum_validator(Compression)]
