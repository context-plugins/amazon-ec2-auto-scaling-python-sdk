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
from ..errors.delete_lifecycle_hook_error import DeleteLifecycleHookErrorBody, delete_lifecycle_hook_error_mapper
from ..errors.describe_lifecycle_hooks_error import (
    DescribeLifecycleHooksErrorBody,
    describe_lifecycle_hooks_error_mapper,
)
from ..errors.put_lifecycle_hook_error import PutLifecycleHookErrorBody, put_lifecycle_hook_error_mapper
from ..models.action_delete_lifecycle_hook_request import (
    ActionDeleteLifecycleHookRequest,
    ActionDeleteLifecycleHookRequestDict,
)
from ..models.action_describe_lifecycle_hooks_request import (
    ActionDescribeLifecycleHooksRequest,
    ActionDescribeLifecycleHooksRequestDict,
)
from ..models.action_put_lifecycle_hook_request import ActionPutLifecycleHookRequest, ActionPutLifecycleHookRequestDict
from ..server.server import Server


class LifecycleHookApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LifecycleHookApiWithRawResponse(client, server, auth)

    def delete_lifecycle_hook(
        self,
        body: ActionDeleteLifecycleHookRequest | ActionDeleteLifecycleHookRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified lifecycle hook. If there are any outstanding lifecycle actions, they are completed
        first (ABANDON for launching instances, CONTINUE for terminating instances).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_lifecycle_hook(body, request_options=request_options))

    def describe_lifecycle_hooks(
        self,
        body: ActionDescribeLifecycleHooksRequest | ActionDescribeLifecycleHooksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the lifecycle hooks for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_lifecycle_hooks(body, request_options=request_options))

    def put_lifecycle_hook(
        self,
        body: ActionPutLifecycleHookRequest | ActionPutLifecycleHookRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a lifecycle hook for the specified Auto Scaling group. Lifecycle hooks let you create
        solutions that are aware of events in the Auto Scaling instance lifecycle, and then perform a custom action on
        instances when the corresponding lifecycle event occurs. This step is a part of the procedure for adding a
        lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch configuration with a user
        data script that runs while an instance is in a wait state due to a lifecycle hook. (Optional) Create a Lambda
        function and a rule that allows Amazon EventBridge to invoke your Lambda function when an instance is put into a
        wait state due to a lifecycle hook. (Optional) Create a notification target and an IAM role. The target can be
        either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2 Auto Scaling to publish lifecycle
        notifications to the target. Create the lifecycle hook. Specify whether the hook is used when the instances
        launch or terminate. If you need more time, record the lifecycle action heartbeat to keep the instance in a wait
        state using the RecordLifecycleActionHeartbeat API call. If you finish before the timeout period

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_lifecycle_hook(body, request_options=request_options))

    @property
    def with_raw_response(self) -> LifecycleHookApiWithRawResponse:
        return self._with_raw_response


class AsyncLifecycleHookApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLifecycleHookApiWithRawResponse(client, server, auth)

    async def delete_lifecycle_hook(
        self,
        body: ActionDeleteLifecycleHookRequest | ActionDeleteLifecycleHookRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified lifecycle hook. If there are any outstanding lifecycle actions, they are completed
        first (ABANDON for launching instances, CONTINUE for terminating instances).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_lifecycle_hook(body, request_options=request_options))

    async def describe_lifecycle_hooks(
        self,
        body: ActionDescribeLifecycleHooksRequest | ActionDescribeLifecycleHooksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the lifecycle hooks for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_lifecycle_hooks(body, request_options=request_options))

    async def put_lifecycle_hook(
        self,
        body: ActionPutLifecycleHookRequest | ActionPutLifecycleHookRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a lifecycle hook for the specified Auto Scaling group. Lifecycle hooks let you create
        solutions that are aware of events in the Auto Scaling instance lifecycle, and then perform a custom action on
        instances when the corresponding lifecycle event occurs. This step is a part of the procedure for adding a
        lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch configuration with a user
        data script that runs while an instance is in a wait state due to a lifecycle hook. (Optional) Create a Lambda
        function and a rule that allows Amazon EventBridge to invoke your Lambda function when an instance is put into a
        wait state due to a lifecycle hook. (Optional) Create a notification target and an IAM role. The target can be
        either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2 Auto Scaling to publish lifecycle
        notifications to the target. Create the lifecycle hook. Specify whether the hook is used when the instances
        launch or terminate. If you need more time, record the lifecycle action heartbeat to keep the instance in a wait
        state using the RecordLifecycleActionHeartbeat API call. If you finish before the timeout period

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_lifecycle_hook(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLifecycleHookApiWithRawResponse:
        return self._with_raw_response


class LifecycleHookApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_lifecycle_hook(
        self,
        body: ActionDeleteLifecycleHookRequest | ActionDeleteLifecycleHookRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLifecycleHookErrorBody]:
        """Deletes the specified lifecycle hook. If there are any outstanding lifecycle actions, they are completed
        first (ABANDON for launching instances, CONTINUE for terminating instances).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLifecycleHook"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLifecycleHookRequest | ActionDeleteLifecycleHookRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_lifecycle_hook_error_mapper,
            request_options=request_options,
        )

    def describe_lifecycle_hooks(
        self,
        body: ActionDescribeLifecycleHooksRequest | ActionDescribeLifecycleHooksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLifecycleHooksErrorBody]:
        """Gets information about the lifecycle hooks for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLifecycleHooks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLifecycleHooksRequest | ActionDescribeLifecycleHooksRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_lifecycle_hooks_error_mapper,
            request_options=request_options,
        )

    def put_lifecycle_hook(
        self,
        body: ActionPutLifecycleHookRequest | ActionPutLifecycleHookRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutLifecycleHookErrorBody]:
        """Creates or updates a lifecycle hook for the specified Auto Scaling group. Lifecycle hooks let you create
        solutions that are aware of events in the Auto Scaling instance lifecycle, and then perform a custom action on
        instances when the corresponding lifecycle event occurs. This step is a part of the procedure for adding a
        lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch configuration with a user
        data script that runs while an instance is in a wait state due to a lifecycle hook. (Optional) Create a Lambda
        function and a rule that allows Amazon EventBridge to invoke your Lambda function when an instance is put into a
        wait state due to a lifecycle hook. (Optional) Create a notification target and an IAM role. The target can be
        either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2 Auto Scaling to publish lifecycle
        notifications to the target. Create the lifecycle hook. Specify whether the hook is used when the instances
        launch or terminate. If you need more time, record the lifecycle action heartbeat to keep the instance in a wait
        state using the RecordLifecycleActionHeartbeat API call. If you finish before the timeout period

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutLifecycleHook"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutLifecycleHookRequest | ActionPutLifecycleHookRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_lifecycle_hook_error_mapper,
            request_options=request_options,
        )


class AsyncLifecycleHookApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_lifecycle_hook(
        self,
        body: ActionDeleteLifecycleHookRequest | ActionDeleteLifecycleHookRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLifecycleHookErrorBody]:
        """Deletes the specified lifecycle hook. If there are any outstanding lifecycle actions, they are completed
        first (ABANDON for launching instances, CONTINUE for terminating instances).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLifecycleHook"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLifecycleHookRequest | ActionDeleteLifecycleHookRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_lifecycle_hook_error_mapper,
            request_options=request_options,
        )

    async def describe_lifecycle_hooks(
        self,
        body: ActionDescribeLifecycleHooksRequest | ActionDescribeLifecycleHooksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLifecycleHooksErrorBody]:
        """Gets information about the lifecycle hooks for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLifecycleHooks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLifecycleHooksRequest | ActionDescribeLifecycleHooksRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_lifecycle_hooks_error_mapper,
            request_options=request_options,
        )

    async def put_lifecycle_hook(
        self,
        body: ActionPutLifecycleHookRequest | ActionPutLifecycleHookRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutLifecycleHookErrorBody]:
        """Creates or updates a lifecycle hook for the specified Auto Scaling group. Lifecycle hooks let you create
        solutions that are aware of events in the Auto Scaling instance lifecycle, and then perform a custom action on
        instances when the corresponding lifecycle event occurs. This step is a part of the procedure for adding a
        lifecycle hook to an Auto Scaling group: (Optional) Create a launch template or launch configuration with a user
        data script that runs while an instance is in a wait state due to a lifecycle hook. (Optional) Create a Lambda
        function and a rule that allows Amazon EventBridge to invoke your Lambda function when an instance is put into a
        wait state due to a lifecycle hook. (Optional) Create a notification target and an IAM role. The target can be
        either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2 Auto Scaling to publish lifecycle
        notifications to the target. Create the lifecycle hook. Specify whether the hook is used when the instances
        launch or terminate. If you need more time, record the lifecycle action heartbeat to keep the instance in a wait
        state using the RecordLifecycleActionHeartbeat API call. If you finish before the timeout period

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutLifecycleHook"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutLifecycleHookRequest | ActionPutLifecycleHookRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_lifecycle_hook_error_mapper,
            request_options=request_options,
        )
