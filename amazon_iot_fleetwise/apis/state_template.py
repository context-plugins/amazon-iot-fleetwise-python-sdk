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
from ..errors.create_state_template_error import CreateStateTemplateErrorBody, create_state_template_error_mapper
from ..errors.delete_state_template_error import DeleteStateTemplateErrorBody, delete_state_template_error_mapper
from ..errors.get_state_template_error import GetStateTemplateErrorBody, get_state_template_error_mapper
from ..errors.list_state_templates_error import ListStateTemplatesErrorBody, list_state_templates_error_mapper
from ..errors.update_state_template_error import UpdateStateTemplateErrorBody, update_state_template_error_mapper
from ..models.enums.x_amz_target_aws_io_t_fleet_wise_state_template_api import (
    XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr,
)
from ..models.enums.x_amz_target_delete_state_template import XAmzTargetDeleteStateTemplateOrStr
from ..models.enums.x_amz_target_get_state_template import XAmzTargetGetStateTemplateOrStr
from ..models.enums.x_amz_target_list_state_templates import XAmzTargetListStateTemplatesOrStr
from ..models.enums.x_amz_target_update_state_template import XAmzTargetUpdateStateTemplateOrStr
from ..server.server import Server


class StateTemplate:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StateTemplateWithRawResponse(client, server, auth)

    def create_state_template(
        self,
        x_amz_target: XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a state template. State templates contain state properties, which are signals that belong to a signal
        catalog that is synchronized between the Amazon Web Services IoT FleetWise Edge and the Amazon Web Services
        Cloud. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information,
        see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                InvalidSignalsException; LimitExceededException; ValidationException ResourceNotFoundException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_state_template(x_amz_target, request_options=request_options))

    def delete_state_template(
        self, x_amz_target: XAmzTargetDeleteStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a state template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_state_template(x_amz_target, request_options=request_options))

    def get_state_template(
        self, x_amz_target: XAmzTargetGetStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a state template. Access to certain Amazon Web Services IoT FleetWise features is
        currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_state_template(x_amz_target, request_options=request_options))

    def list_state_templates(
        self, x_amz_target: XAmzTargetListStateTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists information about created state templates. Access to certain Amazon Web Services IoT FleetWise features
        is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon
        Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_state_templates(x_amz_target, request_options=request_options))

    def update_state_template(
        self, x_amz_target: XAmzTargetUpdateStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a state template. Access to certain Amazon Web Services IoT FleetWise features is currently gated.
        For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT
        FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException InvalidSignalsException;
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_state_template(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> StateTemplateWithRawResponse:
        return self._with_raw_response


class AsyncStateTemplate:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStateTemplateWithRawResponse(client, server, auth)

    async def create_state_template(
        self,
        x_amz_target: XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a state template. State templates contain state properties, which are signals that belong to a signal
        catalog that is synchronized between the Amazon Web Services IoT FleetWise Edge and the Amazon Web Services
        Cloud. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information,
        see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException; InternalServerException
                InvalidSignalsException; LimitExceededException; ValidationException ResourceNotFoundException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_state_template(x_amz_target, request_options=request_options)
        )

    async def delete_state_template(
        self,
        x_amz_target: XAmzTargetDeleteStateTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a state template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_state_template(x_amz_target, request_options=request_options)
        )

    async def get_state_template(
        self, x_amz_target: XAmzTargetGetStateTemplateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about a state template. Access to certain Amazon Web Services IoT FleetWise features is
        currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_state_template(x_amz_target, request_options=request_options))

    async def list_state_templates(
        self,
        x_amz_target: XAmzTargetListStateTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists information about created state templates. Access to certain Amazon Web Services IoT FleetWise features
        is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon
        Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_state_templates(x_amz_target, request_options=request_options))

    async def update_state_template(
        self,
        x_amz_target: XAmzTargetUpdateStateTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a state template. Access to certain Amazon Web Services IoT FleetWise features is currently gated.
        For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT
        FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException; InternalServerException InvalidSignalsException;
                LimitExceededException; ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_state_template(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncStateTemplateWithRawResponse:
        return self._with_raw_response


class StateTemplateWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_state_template(
        self,
        x_amz_target: XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStateTemplateErrorBody]:
        """Creates a state template. State templates contain state properties, which are signals that belong to a signal
        catalog that is synchronized between the Amazon Web Services IoT FleetWise Edge and the Amazon Web Services
        Cloud. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information,
        see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateStateTemplate"),
            headers=[
                param[XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_state_template_error_mapper,
            request_options=request_options,
        )

    def delete_state_template(
        self, x_amz_target: XAmzTargetDeleteStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteStateTemplateErrorBody]:
        """Deletes a state template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteStateTemplate"),
            headers=[
                param[XAmzTargetDeleteStateTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_state_template_error_mapper,
            request_options=request_options,
        )

    def get_state_template(
        self, x_amz_target: XAmzTargetGetStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStateTemplateErrorBody]:
        """Retrieves information about a state template. Access to certain Amazon Web Services IoT FleetWise features is
        currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetStateTemplate"),
            headers=[
                param[XAmzTargetGetStateTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_state_template_error_mapper,
            request_options=request_options,
        )

    def list_state_templates(
        self, x_amz_target: XAmzTargetListStateTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListStateTemplatesErrorBody]:
        """Lists information about created state templates. Access to certain Amazon Web Services IoT FleetWise features
        is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon
        Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListStateTemplates"),
            headers=[
                param[XAmzTargetListStateTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_state_templates_error_mapper,
            request_options=request_options,
        )

    def update_state_template(
        self, x_amz_target: XAmzTargetUpdateStateTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateStateTemplateErrorBody]:
        """Updates a state template. Access to certain Amazon Web Services IoT FleetWise features is currently gated.
        For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT
        FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateStateTemplate"),
            headers=[
                param[XAmzTargetUpdateStateTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_state_template_error_mapper,
            request_options=request_options,
        )


class AsyncStateTemplateWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_state_template(
        self,
        x_amz_target: XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStateTemplateErrorBody]:
        """Creates a state template. State templates contain state properties, which are signals that belong to a signal
        catalog that is synchronized between the Amazon Web Services IoT FleetWise Edge and the Amazon Web Services
        Cloud. Access to certain Amazon Web Services IoT FleetWise features is currently gated. For more information,
        see Amazon Web Services Region and feature availability in the Amazon Web Services IoT FleetWise Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateStateTemplate"),
            headers=[
                param[XAmzTargetAwsIoTFleetWiseStateTemplateApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_state_template_error_mapper,
            request_options=request_options,
        )

    async def delete_state_template(
        self,
        x_amz_target: XAmzTargetDeleteStateTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteStateTemplateErrorBody]:
        """Deletes a state template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteStateTemplate"),
            headers=[
                param[XAmzTargetDeleteStateTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_state_template_error_mapper,
            request_options=request_options,
        )

    async def get_state_template(
        self, x_amz_target: XAmzTargetGetStateTemplateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStateTemplateErrorBody]:
        """Retrieves information about a state template. Access to certain Amazon Web Services IoT FleetWise features is
        currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon Web
        Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetStateTemplate"),
            headers=[
                param[XAmzTargetGetStateTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_state_template_error_mapper,
            request_options=request_options,
        )

    async def list_state_templates(
        self,
        x_amz_target: XAmzTargetListStateTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStateTemplatesErrorBody]:
        """Lists information about created state templates. Access to certain Amazon Web Services IoT FleetWise features
        is currently gated. For more information, see Amazon Web Services Region and feature availability in the Amazon
        Web Services IoT FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListStateTemplates"),
            headers=[
                param[XAmzTargetListStateTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_state_templates_error_mapper,
            request_options=request_options,
        )

    async def update_state_template(
        self,
        x_amz_target: XAmzTargetUpdateStateTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateStateTemplateErrorBody]:
        """Updates a state template. Access to certain Amazon Web Services IoT FleetWise features is currently gated.
        For more information, see Amazon Web Services Region and feature availability in the Amazon Web Services IoT
        FleetWise Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateStateTemplate"),
            headers=[
                param[XAmzTargetUpdateStateTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_state_template_error_mapper,
            request_options=request_options,
        )
