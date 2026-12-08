from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerMode(str, Enum):
    """Whether to collect data for all triggering events (ALWAYS). Specify (RISING_EDGE), or specify only when the
    condition first evaluates to false. For example, triggering on "AirbagDeployed"; Users aren't interested on
    triggering when the airbag is already exploded; they only care about the change from not deployed =&gt; deployed."""

    ALWAYS = "ALWAYS"
    RISING_EDGE = "RISING_EDGE"

    __str__ = str.__str__


TriggerModeOrStr: TypeAlias = Annotated[TriggerMode | str, open_enum_validator(TriggerMode)]
