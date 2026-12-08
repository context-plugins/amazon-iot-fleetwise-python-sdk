from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogType(str, Enum):
    """The type of log to send data to Amazon CloudWatch Logs."""

    OFF = "OFF"
    ERROR = "ERROR"

    __str__ = str.__str__


LogTypeOrStr: TypeAlias = Annotated[LogType | str, open_enum_validator(LogType)]
