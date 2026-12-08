from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DiagnosticsMode(str, Enum):
    """Option for a vehicle to send diagnostic trouble codes to Amazon Web Services IoT FleetWise. If you want to send
    diagnostic trouble codes, use SEND_ACTIVE_DTCS. If it's not specified, OFF is used. Default: OFF"""

    OFF = "OFF"
    SEND_ACTIVE_DTCS = "SEND_ACTIVE_DTCS"

    __str__ = str.__str__


DiagnosticsModeOrStr: TypeAlias = Annotated[DiagnosticsMode | str, open_enum_validator(DiagnosticsMode)]
