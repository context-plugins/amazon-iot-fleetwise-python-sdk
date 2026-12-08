from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_resources import IamResources, IamResourcesDict
from .timestream_resources import TimestreamResources, TimestreamResourcesDict


class RegisterAccountRequest(SdkBaseModel):
    timestream_resources: Optional[TimestreamResources] = Field(default=UNSET, alias="timestreamResources")
    iam_resources: Optional[IamResources] = Field(default=UNSET, alias="iamResources")


class RegisterAccountRequestDict(TypedDict):
    timestream_resources: NotRequired[TimestreamResourcesDict]
    iam_resources: NotRequired[IamResourcesDict]
