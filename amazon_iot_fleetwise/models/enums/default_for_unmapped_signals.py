from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultForUnmappedSignals(str, Enum):
    """Use default decoders for all unmapped signals in the model. You don't need to provide any detailed decoding
    information. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information,
    see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer Guide."""

    CUSTOM_DECODING = "CUSTOM_DECODING"

    __str__ = str.__str__


DefaultForUnmappedSignalsOrStr: TypeAlias = Annotated[
    DefaultForUnmappedSignals | str, open_enum_validator(DefaultForUnmappedSignals)
]
