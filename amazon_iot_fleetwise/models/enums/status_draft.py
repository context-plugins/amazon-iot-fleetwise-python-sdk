from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDraft(str, Enum):
    """The state of the vehicle model. If the status is ACTIVE, the vehicle model can't be edited. If the status is
    DRAFT, you can edit the vehicle model."""

    ACTIVE = "ACTIVE"
    DRAFT = "DRAFT"
    INVALID = "INVALID"
    VALIDATING = "VALIDATING"

    __str__ = str.__str__


StatusDraftOrStr: TypeAlias = Annotated[StatusDraft | str, open_enum_validator(StatusDraft)]
