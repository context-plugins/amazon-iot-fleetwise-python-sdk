from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_unknown_operation import ReasonUnknownOperationOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str
    reason: Optional[ReasonUnknownOperationOrStr] = UNSET
    """The reason the input failed to satisfy the constraints specified by an Amazon Web Services service."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """The list of fields that fail to satisfy the constraints specified by an Amazon Web Services service."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: NotRequired[ReasonUnknownOperationOrStr]
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
