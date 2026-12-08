from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageCompressionFormat(str, Enum):
    """By default, stored data is compressed as a .gzip file. Compressed files have a reduced file size, which can
    optimize the cost of data storage."""

    NONE = "NONE"
    GZIP = "GZIP"

    __str__ = str.__str__


StorageCompressionFormatOrStr: TypeAlias = Annotated[
    StorageCompressionFormat | str, open_enum_validator(StorageCompressionFormat)
]
