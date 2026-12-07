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
from ..errors.batch_delete_scheduled_action_error import (
    BatchDeleteScheduledActionErrorBody,
    batch_delete_scheduled_action_error_mapper,
)
from ..errors.delete_scheduled_action_error import DeleteScheduledActionErrorBody, delete_scheduled_action_error_mapper
from ..errors.describe_scheduled_actions_error import (
    DescribeScheduledActionsErrorBody,
    describe_scheduled_actions_error_mapper,
)
from ..models.action_batch_delete_scheduled_action_request import (
    ActionBatchDeleteScheduledActionRequest,
    ActionBatchDeleteScheduledActionRequestDict,
)
from ..models.action_delete_scheduled_action_request import (
    ActionDeleteScheduledActionRequest,
    ActionDeleteScheduledActionRequestDict,
)
from ..models.action_describe_scheduled_actions_request import (
    ActionDescribeScheduledActionsRequest,
    ActionDescribeScheduledActionsRequestDict,
)
from ..server.server import Server


class ScheduledAction:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ScheduledActionWithRawResponse(client, server, auth)

    def batch_delete_scheduled_action(
        self,
        body: ActionBatchDeleteScheduledActionRequest | ActionBatchDeleteScheduledActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes one or more scheduled actions for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_delete_scheduled_action(body, request_options=request_options))

    def delete_scheduled_action(
        self,
        body: ActionDeleteScheduledActionRequest | ActionDeleteScheduledActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified scheduled action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_scheduled_action(body, request_options=request_options))

    def describe_scheduled_actions(
        self,
        body: ActionDescribeScheduledActionsRequest | ActionDescribeScheduledActionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the scheduled actions that haven't run or that have not reached their end time. To
        describe the scaling activities for scheduled actions that have already run, call the DescribeScalingActivities
        API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_scheduled_actions(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ScheduledActionWithRawResponse:
        return self._with_raw_response


class AsyncScheduledAction:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncScheduledActionWithRawResponse(client, server, auth)

    async def batch_delete_scheduled_action(
        self,
        body: ActionBatchDeleteScheduledActionRequest | ActionBatchDeleteScheduledActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes one or more scheduled actions for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_scheduled_action(body, request_options=request_options)
        )

    async def delete_scheduled_action(
        self,
        body: ActionDeleteScheduledActionRequest | ActionDeleteScheduledActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified scheduled action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_scheduled_action(body, request_options=request_options))

    async def describe_scheduled_actions(
        self,
        body: ActionDescribeScheduledActionsRequest | ActionDescribeScheduledActionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the scheduled actions that haven't run or that have not reached their end time. To
        describe the scaling activities for scheduled actions that have already run, call the DescribeScalingActivities
        API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_scheduled_actions(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncScheduledActionWithRawResponse:
        return self._with_raw_response


class ScheduledActionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_delete_scheduled_action(
        self,
        body: ActionBatchDeleteScheduledActionRequest | ActionBatchDeleteScheduledActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteScheduledActionErrorBody]:
        """Deletes one or more scheduled actions for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchDeleteScheduledAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionBatchDeleteScheduledActionRequest | ActionBatchDeleteScheduledActionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_delete_scheduled_action_error_mapper,
            request_options=request_options,
        )

    def delete_scheduled_action(
        self,
        body: ActionDeleteScheduledActionRequest | ActionDeleteScheduledActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteScheduledActionErrorBody]:
        """Deletes the specified scheduled action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteScheduledAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteScheduledActionRequest | ActionDeleteScheduledActionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_scheduled_action_error_mapper,
            request_options=request_options,
        )

    def describe_scheduled_actions(
        self,
        body: ActionDescribeScheduledActionsRequest | ActionDescribeScheduledActionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeScheduledActionsErrorBody]:
        """Gets information about the scheduled actions that haven't run or that have not reached their end time. To
        describe the scaling activities for scheduled actions that have already run, call the DescribeScalingActivities
        API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeScheduledActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeScheduledActionsRequest | ActionDescribeScheduledActionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_scheduled_actions_error_mapper,
            request_options=request_options,
        )


class AsyncScheduledActionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_delete_scheduled_action(
        self,
        body: ActionBatchDeleteScheduledActionRequest | ActionBatchDeleteScheduledActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteScheduledActionErrorBody]:
        """Deletes one or more scheduled actions for the specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BatchDeleteScheduledAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionBatchDeleteScheduledActionRequest | ActionBatchDeleteScheduledActionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_delete_scheduled_action_error_mapper,
            request_options=request_options,
        )

    async def delete_scheduled_action(
        self,
        body: ActionDeleteScheduledActionRequest | ActionDeleteScheduledActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteScheduledActionErrorBody]:
        """Deletes the specified scheduled action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteScheduledAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteScheduledActionRequest | ActionDeleteScheduledActionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_scheduled_action_error_mapper,
            request_options=request_options,
        )

    async def describe_scheduled_actions(
        self,
        body: ActionDescribeScheduledActionsRequest | ActionDescribeScheduledActionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeScheduledActionsErrorBody]:
        """Gets information about the scheduled actions that haven't run or that have not reached their end time. To
        describe the scaling activities for scheduled actions that have already run, call the DescribeScalingActivities
        API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeScheduledActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeScheduledActionsRequest | ActionDescribeScheduledActionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_scheduled_actions_error_mapper,
            request_options=request_options,
        )
