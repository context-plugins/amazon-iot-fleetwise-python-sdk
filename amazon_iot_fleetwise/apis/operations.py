from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.get_encryption_configuration_error import (
    GetEncryptionConfigurationErrorBody,
    get_encryption_configuration_error_mapper,
)
from ..errors.put_encryption_configuration_error import (
    PutEncryptionConfigurationErrorBody,
    put_encryption_configuration_error_mapper,
)
from ..models.enums.x_amz_target_aws_io_t_fleet_wise_operations_api import XAmzTargetAwsIoTFleetWiseOperationsApiOrStr
from ..models.enums.x_amz_target_put_encryption_configuration import XAmzTargetPutEncryptionConfigurationOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def get_encryption_configuration(
        self,
        x_amz_target: XAmzTargetAwsIoTFleetWiseOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the encryption configuration for resources and data in Amazon Web Services IoT FleetWise.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_encryption_configuration(x_amz_target, request_options=request_options)
        )

    def put_encryption_configuration(
        self,
        x_amz_target: XAmzTargetPutEncryptionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the encryption configuration. Amazon Web Services IoT FleetWise can encrypt your data and
        resources using an Amazon Web Services managed key. Or, you can use a KMS key that you own and manage. For more
        information, see Data encryption in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_encryption_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def get_encryption_configuration(
        self,
        x_amz_target: XAmzTargetAwsIoTFleetWiseOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the encryption configuration for resources and data in Amazon Web Services IoT FleetWise.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_encryption_configuration(x_amz_target, request_options=request_options)
        )

    async def put_encryption_configuration(
        self,
        x_amz_target: XAmzTargetPutEncryptionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the encryption configuration. Amazon Web Services IoT FleetWise can encrypt your data and
        resources using an Amazon Web Services managed key. Or, you can use a KMS key that you own and manage. For more
        information, see Data encryption in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_encryption_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_encryption_configuration(
        self,
        x_amz_target: XAmzTargetAwsIoTFleetWiseOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEncryptionConfigurationErrorBody]:
        """Retrieves the encryption configuration for resources and data in Amazon Web Services IoT FleetWise.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEncryptionConfiguration"),
            headers=[
                param[XAmzTargetAwsIoTFleetWiseOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_encryption_configuration_error_mapper,
            request_options=request_options,
        )

    def put_encryption_configuration(
        self,
        x_amz_target: XAmzTargetPutEncryptionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutEncryptionConfigurationErrorBody]:
        """Creates or updates the encryption configuration. Amazon Web Services IoT FleetWise can encrypt your data and
        resources using an Amazon Web Services managed key. Or, you can use a KMS key that you own and manage. For more
        information, see Data encryption in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEncryptionConfiguration"),
            headers=[
                param[XAmzTargetPutEncryptionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_encryption_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_encryption_configuration(
        self,
        x_amz_target: XAmzTargetAwsIoTFleetWiseOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEncryptionConfigurationErrorBody]:
        """Retrieves the encryption configuration for resources and data in Amazon Web Services IoT FleetWise.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEncryptionConfiguration"),
            headers=[
                param[XAmzTargetAwsIoTFleetWiseOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_encryption_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_encryption_configuration(
        self,
        x_amz_target: XAmzTargetPutEncryptionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutEncryptionConfigurationErrorBody]:
        """Creates or updates the encryption configuration. Amazon Web Services IoT FleetWise can encrypt your data and
        resources using an Amazon Web Services managed key. Or, you can use a KMS key that you own and manage. For more
        information, see Data encryption in the Amazon Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEncryptionConfiguration"),
            headers=[
                param[XAmzTargetPutEncryptionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_encryption_configuration_error_mapper,
            request_options=request_options,
        )
