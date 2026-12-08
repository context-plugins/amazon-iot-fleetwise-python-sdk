from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataFormat(str, Enum):
    """Specify the format that files are saved in the Amazon S3 bucket. You can save files in an Apache Parquet or JSON
    format. Parquet - Store data in a columnar storage file format. Parquet is optimal for fast data retrieval and can
    reduce costs. This option is selected by default. JSON - Store data in a standard text-based JSON file format."""

    JSON = "JSON"
    PARQUET = "PARQUET"

    __str__ = str.__str__


DataFormatOrStr: TypeAlias = Annotated[DataFormat | str, open_enum_validator(DataFormat)]
