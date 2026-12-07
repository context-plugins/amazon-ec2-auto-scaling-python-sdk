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
    form_body,
    param,
    unwrap,
)
from ..errors.delete_notification_configuration_error import (
    DeleteNotificationConfigurationErrorBody,
    delete_notification_configuration_error_mapper,
)
from ..errors.describe_notification_configurations_error import (
    DescribeNotificationConfigurationsErrorBody,
    describe_notification_configurations_error_mapper,
)
from ..errors.put_notification_configuration_error import (
    PutNotificationConfigurationErrorBody,
    put_notification_configuration_error_mapper,
)
from ..models.action_delete_notification_configuration_request import (
    ActionDeleteNotificationConfigurationRequest,
    ActionDeleteNotificationConfigurationRequestDict,
)
from ..models.action_describe_notification_configurations_request import (
    ActionDescribeNotificationConfigurationsRequest,
    ActionDescribeNotificationConfigurationsRequestDict,
)
from ..models.action_put_notification_configuration_request import (
    ActionPutNotificationConfigurationRequest,
    ActionPutNotificationConfigurationRequestDict,
)
from ..server.server import Server


class NotificationConfigurationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NotificationConfigurationApiWithRawResponse(client, server, auth)

    def delete_notification_configuration(
        self,
        body: ActionDeleteNotificationConfigurationRequest | ActionDeleteNotificationConfigurationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified notification.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_notification_configuration(body, request_options=request_options))

    def describe_notification_configurations(
        self,
        body: ActionDescribeNotificationConfigurationsRequest | ActionDescribeNotificationConfigurationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the Amazon SNS notifications that are configured for one or more Auto Scaling groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_notification_configurations(body, request_options=request_options)
        )

    def put_notification_configuration(
        self,
        body: ActionPutNotificationConfigurationRequest | ActionPutNotificationConfigurationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configures an Auto Scaling group to send notifications when specified events take place. Subscribers to the
        specified topic can have messages delivered to an endpoint such as a web server or an email address. This
        configuration overwrites any existing configuration. For more information, see Amazon SNS notification options
        for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. If you exceed your maximum limit of SNS
        topics, which is 10 per Auto Scaling group, the call fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_notification_configuration(body, request_options=request_options))

    @property
    def with_raw_response(self) -> NotificationConfigurationApiWithRawResponse:
        return self._with_raw_response


class AsyncNotificationConfigurationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNotificationConfigurationApiWithRawResponse(client, server, auth)

    async def delete_notification_configuration(
        self,
        body: ActionDeleteNotificationConfigurationRequest | ActionDeleteNotificationConfigurationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified notification.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_notification_configuration(body, request_options=request_options)
        )

    async def describe_notification_configurations(
        self,
        body: ActionDescribeNotificationConfigurationsRequest | ActionDescribeNotificationConfigurationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the Amazon SNS notifications that are configured for one or more Auto Scaling groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_notification_configurations(body, request_options=request_options)
        )

    async def put_notification_configuration(
        self,
        body: ActionPutNotificationConfigurationRequest | ActionPutNotificationConfigurationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures an Auto Scaling group to send notifications when specified events take place. Subscribers to the
        specified topic can have messages delivered to an endpoint such as a web server or an email address. This
        configuration overwrites any existing configuration. For more information, see Amazon SNS notification options
        for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. If you exceed your maximum limit of SNS
        topics, which is 10 per Auto Scaling group, the call fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_notification_configuration(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncNotificationConfigurationApiWithRawResponse:
        return self._with_raw_response


class NotificationConfigurationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_notification_configuration(
        self,
        body: ActionDeleteNotificationConfigurationRequest | ActionDeleteNotificationConfigurationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteNotificationConfigurationErrorBody]:
        """Deletes the specified notification.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNotificationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteNotificationConfigurationRequest | ActionDeleteNotificationConfigurationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_notification_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_notification_configurations(
        self,
        body: ActionDescribeNotificationConfigurationsRequest | ActionDescribeNotificationConfigurationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeNotificationConfigurationsErrorBody]:
        """Gets information about the Amazon SNS notifications that are configured for one or more Auto Scaling groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNotificationConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeNotificationConfigurationsRequest
                        | ActionDescribeNotificationConfigurationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_notification_configurations_error_mapper,
            request_options=request_options,
        )

    def put_notification_configuration(
        self,
        body: ActionPutNotificationConfigurationRequest | ActionPutNotificationConfigurationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutNotificationConfigurationErrorBody]:
        """Configures an Auto Scaling group to send notifications when specified events take place. Subscribers to the
        specified topic can have messages delivered to an endpoint such as a web server or an email address. This
        configuration overwrites any existing configuration. For more information, see Amazon SNS notification options
        for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. If you exceed your maximum limit of SNS
        topics, which is 10 per Auto Scaling group, the call fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutNotificationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPutNotificationConfigurationRequest | ActionPutNotificationConfigurationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_notification_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncNotificationConfigurationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_notification_configuration(
        self,
        body: ActionDeleteNotificationConfigurationRequest | ActionDeleteNotificationConfigurationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteNotificationConfigurationErrorBody]:
        """Deletes the specified notification.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNotificationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteNotificationConfigurationRequest | ActionDeleteNotificationConfigurationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_notification_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_notification_configurations(
        self,
        body: ActionDescribeNotificationConfigurationsRequest | ActionDescribeNotificationConfigurationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeNotificationConfigurationsErrorBody]:
        """Gets information about the Amazon SNS notifications that are configured for one or more Auto Scaling groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNotificationConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeNotificationConfigurationsRequest
                        | ActionDescribeNotificationConfigurationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_notification_configurations_error_mapper,
            request_options=request_options,
        )

    async def put_notification_configuration(
        self,
        body: ActionPutNotificationConfigurationRequest | ActionPutNotificationConfigurationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutNotificationConfigurationErrorBody]:
        """Configures an Auto Scaling group to send notifications when specified events take place. Subscribers to the
        specified topic can have messages delivered to an endpoint such as a web server or an email address. This
        configuration overwrites any existing configuration. For more information, see Amazon SNS notification options
        for Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. If you exceed your maximum limit of SNS
        topics, which is 10 per Auto Scaling group, the call fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutNotificationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPutNotificationConfigurationRequest | ActionPutNotificationConfigurationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_notification_configuration_error_mapper,
            request_options=request_options,
        )
