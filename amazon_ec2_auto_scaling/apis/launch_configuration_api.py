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
from ..errors.create_launch_configuration_error import (
    CreateLaunchConfigurationErrorBody,
    create_launch_configuration_error_mapper,
)
from ..errors.delete_launch_configuration_error import (
    DeleteLaunchConfigurationErrorBody,
    delete_launch_configuration_error_mapper,
)
from ..errors.describe_launch_configurations_error import (
    DescribeLaunchConfigurationsErrorBody,
    describe_launch_configurations_error_mapper,
)
from ..models.action_create_launch_configuration_request import (
    ActionCreateLaunchConfigurationRequest,
    ActionCreateLaunchConfigurationRequestDict,
)
from ..models.action_delete_launch_configuration_request import (
    ActionDeleteLaunchConfigurationRequest,
    ActionDeleteLaunchConfigurationRequestDict,
)
from ..models.action_describe_launch_configurations_request import (
    ActionDescribeLaunchConfigurationsRequest,
    ActionDescribeLaunchConfigurationsRequestDict,
)
from ..server.server import Server


class LaunchConfigurationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LaunchConfigurationApiWithRawResponse(client, server, auth)

    def create_launch_configuration(
        self,
        body: ActionCreateLaunchConfigurationRequest | ActionCreateLaunchConfigurationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a launch configuration. If you exceed your maximum limit of launch configurations, the call fails. To
        query this limit, call the DescribeAccountLimits API. For information about updating this limit, see Quotas for
        Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. For more information, see Launch
        configurations in the Amazon EC2 Auto Scaling User Guide. Amazon EC2 Auto Scaling configures instances launched
        as part of an Auto Scaling group using either a launch template or a launch configuration. We strongly recommend
        that you do not use launch configurations. They do not provide full functionality for Amazon EC2 Auto Scaling or
        Amazon EC2. For information about using launch templates, see Launch templates in the Amazon EC2 Auto Scaling
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsFault; LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_launch_configuration(body, request_options=request_options))

    def delete_launch_configuration(
        self,
        body: ActionDeleteLaunchConfigurationRequest | ActionDeleteLaunchConfigurationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified launch configuration. The launch configuration must not be attached to an Auto Scaling
        group. When this call completes, the launch configuration is no longer available for use.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ResourceInUseFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_launch_configuration(body, request_options=request_options))

    def describe_launch_configurations(
        self,
        body: ActionDescribeLaunchConfigurationsRequest | ActionDescribeLaunchConfigurationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the launch configurations in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_launch_configurations(body, request_options=request_options))

    @property
    def with_raw_response(self) -> LaunchConfigurationApiWithRawResponse:
        return self._with_raw_response


class AsyncLaunchConfigurationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLaunchConfigurationApiWithRawResponse(client, server, auth)

    async def create_launch_configuration(
        self,
        body: ActionCreateLaunchConfigurationRequest | ActionCreateLaunchConfigurationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a launch configuration. If you exceed your maximum limit of launch configurations, the call fails. To
        query this limit, call the DescribeAccountLimits API. For information about updating this limit, see Quotas for
        Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. For more information, see Launch
        configurations in the Amazon EC2 Auto Scaling User Guide. Amazon EC2 Auto Scaling configures instances launched
        as part of an Auto Scaling group using either a launch template or a launch configuration. We strongly recommend
        that you do not use launch configurations. They do not provide full functionality for Amazon EC2 Auto Scaling or
        Amazon EC2. For information about using launch templates, see Launch templates in the Amazon EC2 Auto Scaling
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsFault; LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_launch_configuration(body, request_options=request_options))

    async def delete_launch_configuration(
        self,
        body: ActionDeleteLaunchConfigurationRequest | ActionDeleteLaunchConfigurationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified launch configuration. The launch configuration must not be attached to an Auto Scaling
        group. When this call completes, the launch configuration is no longer available for use.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ResourceInUseFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_launch_configuration(body, request_options=request_options))

    async def describe_launch_configurations(
        self,
        body: ActionDescribeLaunchConfigurationsRequest | ActionDescribeLaunchConfigurationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the launch configurations in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_launch_configurations(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLaunchConfigurationApiWithRawResponse:
        return self._with_raw_response


class LaunchConfigurationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_launch_configuration(
        self,
        body: ActionCreateLaunchConfigurationRequest | ActionCreateLaunchConfigurationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLaunchConfigurationErrorBody]:
        """Creates a launch configuration. If you exceed your maximum limit of launch configurations, the call fails. To
        query this limit, call the DescribeAccountLimits API. For information about updating this limit, see Quotas for
        Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. For more information, see Launch
        configurations in the Amazon EC2 Auto Scaling User Guide. Amazon EC2 Auto Scaling configures instances launched
        as part of an Auto Scaling group using either a launch template or a launch configuration. We strongly recommend
        that you do not use launch configurations. They do not provide full functionality for Amazon EC2 Auto Scaling or
        Amazon EC2. For information about using launch templates, see Launch templates in the Amazon EC2 Auto Scaling
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLaunchConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLaunchConfigurationRequest | ActionCreateLaunchConfigurationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_launch_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_launch_configuration(
        self,
        body: ActionDeleteLaunchConfigurationRequest | ActionDeleteLaunchConfigurationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLaunchConfigurationErrorBody]:
        """Deletes the specified launch configuration. The launch configuration must not be attached to an Auto Scaling
        group. When this call completes, the launch configuration is no longer available for use.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLaunchConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLaunchConfigurationRequest | ActionDeleteLaunchConfigurationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_launch_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_launch_configurations(
        self,
        body: ActionDescribeLaunchConfigurationsRequest | ActionDescribeLaunchConfigurationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLaunchConfigurationsErrorBody]:
        """Gets information about the launch configurations in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLaunchConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLaunchConfigurationsRequest | ActionDescribeLaunchConfigurationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_launch_configurations_error_mapper,
            request_options=request_options,
        )


class AsyncLaunchConfigurationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_launch_configuration(
        self,
        body: ActionCreateLaunchConfigurationRequest | ActionCreateLaunchConfigurationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLaunchConfigurationErrorBody]:
        """Creates a launch configuration. If you exceed your maximum limit of launch configurations, the call fails. To
        query this limit, call the DescribeAccountLimits API. For information about updating this limit, see Quotas for
        Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. For more information, see Launch
        configurations in the Amazon EC2 Auto Scaling User Guide. Amazon EC2 Auto Scaling configures instances launched
        as part of an Auto Scaling group using either a launch template or a launch configuration. We strongly recommend
        that you do not use launch configurations. They do not provide full functionality for Amazon EC2 Auto Scaling or
        Amazon EC2. For information about using launch templates, see Launch templates in the Amazon EC2 Auto Scaling
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLaunchConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLaunchConfigurationRequest | ActionCreateLaunchConfigurationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_launch_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_launch_configuration(
        self,
        body: ActionDeleteLaunchConfigurationRequest | ActionDeleteLaunchConfigurationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLaunchConfigurationErrorBody]:
        """Deletes the specified launch configuration. The launch configuration must not be attached to an Auto Scaling
        group. When this call completes, the launch configuration is no longer available for use.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLaunchConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLaunchConfigurationRequest | ActionDeleteLaunchConfigurationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_launch_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_launch_configurations(
        self,
        body: ActionDescribeLaunchConfigurationsRequest | ActionDescribeLaunchConfigurationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLaunchConfigurationsErrorBody]:
        """Gets information about the launch configurations in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLaunchConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLaunchConfigurationsRequest | ActionDescribeLaunchConfigurationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_launch_configurations_error_mapper,
            request_options=request_options,
        )
