from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimestreamResources(SdkBaseModel):
    timestream_database_name: str = Field(alias="timestreamDatabaseName")
    """The name of the registered Amazon Timestream database."""

    timestream_table_name: str = Field(alias="timestreamTableName")
    """The name of the registered Amazon Timestream database table."""


class TimestreamResourcesDict(TypedDict):
    timestream_database_name: str
    timestream_table_name: str
