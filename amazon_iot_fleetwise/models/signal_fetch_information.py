from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .signal_fetch_config import SignalFetchConfig, SignalFetchConfigDict


class SignalFetchInformation(SdkBaseModel):
    fully_qualified_name: str = Field(alias="fullyQualifiedName")
    """The fully qualified name of the signal to be fetched."""

    signal_fetch_config: SignalFetchConfig = Field(alias="signalFetchConfig")
    """Exactly one member is set."""

    condition_language_version: Optional[int] = Field(default=UNSET, alias="conditionLanguageVersion")
    """The version of the condition language used."""

    actions: list[str]
    """The actions to be performed by the signal fetch."""


class SignalFetchInformationDict(TypedDict):
    fully_qualified_name: str
    signal_fetch_config: SignalFetchConfigDict
    condition_language_version: NotRequired[int]
    actions: list[str]
