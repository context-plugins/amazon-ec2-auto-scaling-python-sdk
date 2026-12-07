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
from ..errors.create_scaling_plan_error import CreateScalingPlanErrorBody, create_scaling_plan_error_mapper
from ..errors.delete_scaling_plan_error import DeleteScalingPlanErrorBody, delete_scaling_plan_error_mapper
from ..errors.describe_scaling_plans_error import DescribeScalingPlansErrorBody, describe_scaling_plans_error_mapper
from ..errors.update_scaling_plan_error import UpdateScalingPlanErrorBody, update_scaling_plan_error_mapper
from ..models.enums.x_amz_target_auto_scaling_scaling_plan_api import XAmzTargetAutoScalingScalingPlanApiOrStr
from ..models.enums.x_amz_target_delete_scaling_plan import XAmzTargetDeleteScalingPlanOrStr
from ..models.enums.x_amz_target_describe_scaling_plans import XAmzTargetDescribeScalingPlansOrStr
from ..models.enums.x_amz_target_update_scaling_plan import XAmzTargetUpdateScalingPlanOrStr
from ..server.server import Server


class ScalingPlanApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ScalingPlanApiWithRawResponse(client, server, auth)

    def create_scaling_plan(
        self,
        x_amz_target: XAmzTargetAutoScalingScalingPlanApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a scaling plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentUpdateException; InternalServiceException LimitExceededException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_scaling_plan(x_amz_target, request_options=request_options))

    def delete_scaling_plan(
        self, x_amz_target: XAmzTargetDeleteScalingPlanOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified scaling plan. Deleting a scaling plan deletes the underlying ScalingInstruction for all
        of the scalable resources that are covered by the plan. If the plan has launched resources or has scaling
        activities in progress, you must delete those resources separately.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentUpdateException; InternalServiceException ObjectNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_scaling_plan(x_amz_target, request_options=request_options))

    def describe_scaling_plans(
        self, x_amz_target: XAmzTargetDescribeScalingPlansOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes one or more of your scaling plans.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentUpdateException; InternalServiceException InvalidNextTokenException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_scaling_plans(x_amz_target, request_options=request_options))

    def update_scaling_plan(
        self, x_amz_target: XAmzTargetUpdateScalingPlanOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified scaling plan. You cannot update a scaling plan if it is in the process of being
        created, updated, or deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentUpdateException; InternalServiceException ObjectNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_scaling_plan(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ScalingPlanApiWithRawResponse:
        return self._with_raw_response


class AsyncScalingPlanApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncScalingPlanApiWithRawResponse(client, server, auth)

    async def create_scaling_plan(
        self,
        x_amz_target: XAmzTargetAutoScalingScalingPlanApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a scaling plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentUpdateException; InternalServiceException LimitExceededException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_scaling_plan(x_amz_target, request_options=request_options))

    async def delete_scaling_plan(
        self,
        x_amz_target: XAmzTargetDeleteScalingPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified scaling plan. Deleting a scaling plan deletes the underlying ScalingInstruction for all
        of the scalable resources that are covered by the plan. If the plan has launched resources or has scaling
        activities in progress, you must delete those resources separately.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentUpdateException; InternalServiceException ObjectNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_scaling_plan(x_amz_target, request_options=request_options))

    async def describe_scaling_plans(
        self,
        x_amz_target: XAmzTargetDescribeScalingPlansOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your scaling plans.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentUpdateException; InternalServiceException InvalidNextTokenException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_scaling_plans(x_amz_target, request_options=request_options)
        )

    async def update_scaling_plan(
        self,
        x_amz_target: XAmzTargetUpdateScalingPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the specified scaling plan. You cannot update a scaling plan if it is in the process of being
        created, updated, or deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentUpdateException; InternalServiceException ObjectNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_scaling_plan(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncScalingPlanApiWithRawResponse:
        return self._with_raw_response


class ScalingPlanApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_scaling_plan(
        self,
        x_amz_target: XAmzTargetAutoScalingScalingPlanApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateScalingPlanErrorBody]:
        """Creates a scaling plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateScalingPlan"),
            headers=[
                param[XAmzTargetAutoScalingScalingPlanApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_scaling_plan_error_mapper,
            request_options=request_options,
        )

    def delete_scaling_plan(
        self, x_amz_target: XAmzTargetDeleteScalingPlanOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteScalingPlanErrorBody]:
        """Deletes the specified scaling plan. Deleting a scaling plan deletes the underlying ScalingInstruction for all
        of the scalable resources that are covered by the plan. If the plan has launched resources or has scaling
        activities in progress, you must delete those resources separately.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteScalingPlan"),
            headers=[
                param[XAmzTargetDeleteScalingPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_scaling_plan_error_mapper,
            request_options=request_options,
        )

    def describe_scaling_plans(
        self, x_amz_target: XAmzTargetDescribeScalingPlansOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeScalingPlansErrorBody]:
        """Describes one or more of your scaling plans.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeScalingPlans"),
            headers=[
                param[XAmzTargetDescribeScalingPlansOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_scaling_plans_error_mapper,
            request_options=request_options,
        )

    def update_scaling_plan(
        self, x_amz_target: XAmzTargetUpdateScalingPlanOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateScalingPlanErrorBody]:
        """Updates the specified scaling plan. You cannot update a scaling plan if it is in the process of being
        created, updated, or deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateScalingPlan"),
            headers=[
                param[XAmzTargetUpdateScalingPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_scaling_plan_error_mapper,
            request_options=request_options,
        )


class AsyncScalingPlanApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_scaling_plan(
        self,
        x_amz_target: XAmzTargetAutoScalingScalingPlanApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateScalingPlanErrorBody]:
        """Creates a scaling plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateScalingPlan"),
            headers=[
                param[XAmzTargetAutoScalingScalingPlanApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_scaling_plan_error_mapper,
            request_options=request_options,
        )

    async def delete_scaling_plan(
        self,
        x_amz_target: XAmzTargetDeleteScalingPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteScalingPlanErrorBody]:
        """Deletes the specified scaling plan. Deleting a scaling plan deletes the underlying ScalingInstruction for all
        of the scalable resources that are covered by the plan. If the plan has launched resources or has scaling
        activities in progress, you must delete those resources separately.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteScalingPlan"),
            headers=[
                param[XAmzTargetDeleteScalingPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_scaling_plan_error_mapper,
            request_options=request_options,
        )

    async def describe_scaling_plans(
        self,
        x_amz_target: XAmzTargetDescribeScalingPlansOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeScalingPlansErrorBody]:
        """Describes one or more of your scaling plans.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeScalingPlans"),
            headers=[
                param[XAmzTargetDescribeScalingPlansOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_scaling_plans_error_mapper,
            request_options=request_options,
        )

    async def update_scaling_plan(
        self,
        x_amz_target: XAmzTargetUpdateScalingPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateScalingPlanErrorBody]:
        """Updates the specified scaling plan. You cannot update a scaling plan if it is in the process of being
        created, updated, or deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateScalingPlan"),
            headers=[
                param[XAmzTargetUpdateScalingPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_scaling_plan_error_mapper,
            request_options=request_options,
        )
