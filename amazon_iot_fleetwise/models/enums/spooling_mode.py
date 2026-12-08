from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SpoolingMode(str, Enum):
    """Determines whether to store collected data after a vehicle lost a connection with the cloud. After a connection
    is re-established, the data is automatically forwarded to Amazon Web Services IoT FleetWise. If you want to store
    collected data when a vehicle loses connection with the cloud, use TO_DISK. If it's not specified, OFF is used.
    Default: OFF"""

    OFF = "OFF"
    TO_DISK = "TO_DISK"

    __str__ = str.__str__


SpoolingModeOrStr: TypeAlias = Annotated[SpoolingMode | str, open_enum_validator(SpoolingMode)]
