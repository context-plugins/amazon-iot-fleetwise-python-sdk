from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_based_collection_scheme import ConditionBasedCollectionScheme, ConditionBasedCollectionSchemeDict
from .time_based_collection_scheme import TimeBasedCollectionScheme, TimeBasedCollectionSchemeDict


class CollectionScheme(SdkBaseModel):
    """Exactly one member is set."""

    time_based_collection_scheme: Optional[TimeBasedCollectionScheme] = Field(
        default=UNSET, alias="timeBasedCollectionScheme"
    )
    condition_based_collection_scheme: Optional[ConditionBasedCollectionScheme] = Field(
        default=UNSET, alias="conditionBasedCollectionScheme"
    )


class CollectionSchemeDict(TypedDict):
    time_based_collection_scheme: NotRequired[TimeBasedCollectionSchemeDict]
    condition_based_collection_scheme: NotRequired[ConditionBasedCollectionSchemeDict]
