from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerModeConditionBasedSignalFetchConfig(str, Enum):
    """Indicates the mode in which the signal fetch is triggered."""

    ALWAYS = "ALWAYS"
    RISING_EDGE = "RISING_EDGE"

    __str__ = str.__str__


TriggerModeConditionBasedSignalFetchConfigOrStr: TypeAlias = Annotated[
    TriggerModeConditionBasedSignalFetchConfig | str, open_enum_validator(TriggerModeConditionBasedSignalFetchConfig)
]
