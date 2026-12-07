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
from ..errors.delete_warm_pool_error import DeleteWarmPoolErrorBody, delete_warm_pool_error_mapper
from ..errors.describe_warm_pool_error import DescribeWarmPoolErrorBody, describe_warm_pool_error_mapper
from ..errors.put_warm_pool_error import PutWarmPoolErrorBody, put_warm_pool_error_mapper
from ..models.action_delete_warm_pool_request import ActionDeleteWarmPoolRequest, ActionDeleteWarmPoolRequestDict
from ..models.action_describe_warm_pool_request import ActionDescribeWarmPoolRequest, ActionDescribeWarmPoolRequestDict
from ..models.action_put_warm_pool_request import ActionPutWarmPoolRequest, ActionPutWarmPoolRequestDict
from ..server.server import Server


class WarmPool:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WarmPoolWithRawResponse(client, server, auth)

    def delete_warm_pool(
        self,
        body: ActionDeleteWarmPoolRequest | ActionDeleteWarmPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the warm pool for the specified Auto Scaling group. For more information, see Warm pools for Amazon
        EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault; ResourceInUseFault; ScalingActivityInProgressFault ResourceContentionFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_warm_pool(body, request_options=request_options))

    def describe_warm_pool(
        self,
        body: ActionDescribeWarmPoolRequest | ActionDescribeWarmPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about a warm pool and its instances. For more information, see Warm pools for Amazon EC2
        Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken; LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_warm_pool(body, request_options=request_options))

    def put_warm_pool(
        self,
        body: ActionPutWarmPoolRequest | ActionPutWarmPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a warm pool for the specified Auto Scaling group. A warm pool is a pool of pre-initialized
        EC2 instances that sits alongside the Auto Scaling group. Whenever your application needs to scale out, the Auto
        Scaling group can draw on the warm pool to meet its new desired capacity. This operation must be called from the
        Region in which the Auto Scaling group was created. You can view the instances in the warm pool using the
        DescribeWarmPool API call. If you are no longer using a warm pool, you can delete it by calling the
        DeleteWarmPool API. For more information, see Warm pools for Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceRefreshInProgressFault; LimitExceededFault ResourceContentionFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_warm_pool(body, request_options=request_options))

    @property
    def with_raw_response(self) -> WarmPoolWithRawResponse:
        return self._with_raw_response


class AsyncWarmPool:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWarmPoolWithRawResponse(client, server, auth)

    async def delete_warm_pool(
        self,
        body: ActionDeleteWarmPoolRequest | ActionDeleteWarmPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the warm pool for the specified Auto Scaling group. For more information, see Warm pools for Amazon
        EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededFault; ResourceInUseFault; ScalingActivityInProgressFault ResourceContentionFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_warm_pool(body, request_options=request_options))

    async def describe_warm_pool(
        self,
        body: ActionDescribeWarmPoolRequest | ActionDescribeWarmPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about a warm pool and its instances. For more information, see Warm pools for Amazon EC2
        Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken; LimitExceededFault ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_warm_pool(body, request_options=request_options))

    async def put_warm_pool(
        self,
        body: ActionPutWarmPoolRequest | ActionPutWarmPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a warm pool for the specified Auto Scaling group. A warm pool is a pool of pre-initialized
        EC2 instances that sits alongside the Auto Scaling group. Whenever your application needs to scale out, the Auto
        Scaling group can draw on the warm pool to meet its new desired capacity. This operation must be called from the
        Region in which the Auto Scaling group was created. You can view the instances in the warm pool using the
        DescribeWarmPool API call. If you are no longer using a warm pool, you can delete it by calling the
        DeleteWarmPool API. For more information, see Warm pools for Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceRefreshInProgressFault; LimitExceededFault ResourceContentionFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.put_warm_pool(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWarmPoolWithRawResponse:
        return self._with_raw_response


class WarmPoolWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_warm_pool(
        self,
        body: ActionDeleteWarmPoolRequest | ActionDeleteWarmPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteWarmPoolErrorBody]:
        """Deletes the warm pool for the specified Auto Scaling group. For more information, see Warm pools for Amazon
        EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteWarmPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteWarmPoolRequest | ActionDeleteWarmPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_warm_pool_error_mapper,
            request_options=request_options,
        )

    def describe_warm_pool(
        self,
        body: ActionDescribeWarmPoolRequest | ActionDescribeWarmPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeWarmPoolErrorBody]:
        """Gets information about a warm pool and its instances. For more information, see Warm pools for Amazon EC2
        Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeWarmPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeWarmPoolRequest | ActionDescribeWarmPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_warm_pool_error_mapper,
            request_options=request_options,
        )

    def put_warm_pool(
        self,
        body: ActionPutWarmPoolRequest | ActionPutWarmPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutWarmPoolErrorBody]:
        """Creates or updates a warm pool for the specified Auto Scaling group. A warm pool is a pool of pre-initialized
        EC2 instances that sits alongside the Auto Scaling group. Whenever your application needs to scale out, the Auto
        Scaling group can draw on the warm pool to meet its new desired capacity. This operation must be called from the
        Region in which the Auto Scaling group was created. You can view the instances in the warm pool using the
        DescribeWarmPool API call. If you are no longer using a warm pool, you can delete it by calling the
        DeleteWarmPool API. For more information, see Warm pools for Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutWarmPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutWarmPoolRequest | ActionPutWarmPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_warm_pool_error_mapper,
            request_options=request_options,
        )


class AsyncWarmPoolWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_warm_pool(
        self,
        body: ActionDeleteWarmPoolRequest | ActionDeleteWarmPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteWarmPoolErrorBody]:
        """Deletes the warm pool for the specified Auto Scaling group. For more information, see Warm pools for Amazon
        EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteWarmPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteWarmPoolRequest | ActionDeleteWarmPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_warm_pool_error_mapper,
            request_options=request_options,
        )

    async def describe_warm_pool(
        self,
        body: ActionDescribeWarmPoolRequest | ActionDescribeWarmPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeWarmPoolErrorBody]:
        """Gets information about a warm pool and its instances. For more information, see Warm pools for Amazon EC2
        Auto Scaling in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeWarmPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeWarmPoolRequest | ActionDescribeWarmPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_warm_pool_error_mapper,
            request_options=request_options,
        )

    async def put_warm_pool(
        self,
        body: ActionPutWarmPoolRequest | ActionPutWarmPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutWarmPoolErrorBody]:
        """Creates or updates a warm pool for the specified Auto Scaling group. A warm pool is a pool of pre-initialized
        EC2 instances that sits alongside the Auto Scaling group. Whenever your application needs to scale out, the Auto
        Scaling group can draw on the warm pool to meet its new desired capacity. This operation must be called from the
        Region in which the Auto Scaling group was created. You can view the instances in the warm pool using the
        DescribeWarmPool API call. If you are no longer using a warm pool, you can delete it by calling the
        DeleteWarmPool API. For more information, see Warm pools for Amazon EC2 Auto Scaling in the Amazon EC2 Auto
        Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutWarmPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutWarmPoolRequest | ActionPutWarmPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_warm_pool_error_mapper,
            request_options=request_options,
        )
