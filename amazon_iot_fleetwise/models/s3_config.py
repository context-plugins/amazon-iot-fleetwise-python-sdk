from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_format import DataFormatOrStr
from .enums.storage_compression_format import StorageCompressionFormatOrStr


class S3Config(SdkBaseModel):
    bucket_arn: str = Field(alias="bucketArn")
    """The Amazon Resource Name (ARN) of the Amazon S3 bucket."""

    data_format: Optional[DataFormatOrStr] = Field(default=UNSET, alias="dataFormat")
    """Specify the format that files are saved in the Amazon S3 bucket. You can save files in an Apache Parquet or JSON
    format. Parquet - Store data in a columnar storage file format. Parquet is optimal for fast data retrieval and can
    reduce costs. This option is selected by default. JSON - Store data in a standard text-based JSON file format."""

    storage_compression_format: Optional[StorageCompressionFormatOrStr] = Field(
        default=UNSET, alias="storageCompressionFormat"
    )
    """By default, stored data is compressed as a .gzip file. Compressed files have a reduced file size, which can
    optimize the cost of data storage."""

    prefix: Optional[str] = UNSET
    """Enter an S3 bucket prefix. The prefix is the string of characters after the bucket name and before the object
    name. You can use the prefix to organize data stored in Amazon S3 buckets. For more information, see Organizing
    objects using prefixes in the Amazon Simple Storage Service User Guide. By default, Amazon Web Services IoT
    FleetWise sets the prefix processed-data/year=YY/month=MM/date=DD/hour=HH/ (in UTC) to data it delivers to Amazon
    S3. You can enter a prefix to append it to this default prefix. For example, if you enter the prefix vehicles, the
    prefix will be vehicles/processed-data/ye"""


class S3ConfigDict(TypedDict):
    bucket_arn: str
    data_format: NotRequired[DataFormatOrStr]
    storage_compression_format: NotRequired[StorageCompressionFormatOrStr]
    prefix: NotRequired[str]
