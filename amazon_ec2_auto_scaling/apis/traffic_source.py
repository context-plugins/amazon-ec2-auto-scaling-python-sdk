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
from ..errors.attach_traffic_sources_error import AttachTrafficSourcesErrorBody, attach_traffic_sources_error_mapper
from ..errors.describe_traffic_sources_error import (
    DescribeTrafficSourcesErrorBody,
    describe_traffic_sources_error_mapper,
)
from ..errors.detach_traffic_sources_error import DetachTrafficSourcesErrorBody, detach_traffic_sources_error_mapper
from ..models.action_attach_traffic_sources_request import (
    ActionAttachTrafficSourcesRequest,
    ActionAttachTrafficSourcesRequestDict,
)
from ..models.action_describe_traffic_sources_request import (
    ActionDescribeTrafficSourcesRequest,
    ActionDescribeTrafficSourcesRequestDict,
)
from ..models.action_detach_traffic_sources_request import (
    ActionDetachTrafficSourcesRequest,
    ActionDetachTrafficSourcesRequestDict,
)
from ..server.server import Server


class TrafficSource:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrafficSourceWithRawResponse(client, server, auth)

    def attach_traffic_sources(
        self,
        body: ActionAttachTrafficSourcesRequest | ActionAttachTrafficSourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches one or more traffic sources to the specified Auto Scaling group. You can use any of the following as
        traffic sources for an Auto Scaling group: Application Load Balancer Classic Load Balancer Gateway Load Balancer
        Network Load Balancer VPC Lattice This operation is additive and does not detach existing traffic sources from
        the Auto Scaling group. After the operation completes, use the DescribeTrafficSources API to return details
        about the state of the attachments between traffic sources and your Auto Scaling group. To detach a traffic
        source from the Auto Scaling group, call the DetachTrafficSources API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceRefreshInProgressFault ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.attach_traffic_sources(body, request_options=request_options))

    def describe_traffic_sources(
        self,
        body: ActionDescribeTrafficSourcesRequest | ActionDescribeTrafficSourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the traffic sources for the specified Auto Scaling group. You can optionally provide a
        traffic source type. If you provide a traffic source type, then the results only include that traffic source
        type. If you do not provide a traffic source type, then the results include all the traffic sources for the
        specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_traffic_sources(body, request_options=request_options))

    def detach_traffic_sources(
        self,
        body: ActionDetachTrafficSourcesRequest | ActionDetachTrafficSourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches one or more traffic sources from the specified Auto Scaling group. When you detach a traffic source,
        it enters the Removing state while deregistering the instances in the group. When all instances are
        deregistered, then you can no longer describe the traffic source using the DescribeTrafficSources API call. The
        instances continue to run.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_traffic_sources(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TrafficSourceWithRawResponse:
        return self._with_raw_response


class AsyncTrafficSource:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrafficSourceWithRawResponse(client, server, auth)

    async def attach_traffic_sources(
        self,
        body: ActionAttachTrafficSourcesRequest | ActionAttachTrafficSourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches one or more traffic sources to the specified Auto Scaling group. You can use any of the following as
        traffic sources for an Auto Scaling group: Application Load Balancer Classic Load Balancer Gateway Load Balancer
        Network Load Balancer VPC Lattice This operation is additive and does not detach existing traffic sources from
        the Auto Scaling group. After the operation completes, use the DescribeTrafficSources API to return details
        about the state of the attachments between traffic sources and your Auto Scaling group. To detach a traffic
        source from the Auto Scaling group, call the DetachTrafficSources API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceRefreshInProgressFault ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.attach_traffic_sources(body, request_options=request_options))

    async def describe_traffic_sources(
        self,
        body: ActionDescribeTrafficSourcesRequest | ActionDescribeTrafficSourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the traffic sources for the specified Auto Scaling group. You can optionally provide a
        traffic source type. If you provide a traffic source type, then the results only include that traffic source
        type. If you do not provide a traffic source type, then the results include all the traffic sources for the
        specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_traffic_sources(body, request_options=request_options))

    async def detach_traffic_sources(
        self,
        body: ActionDetachTrafficSourcesRequest | ActionDetachTrafficSourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches one or more traffic sources from the specified Auto Scaling group. When you detach a traffic source,
        it enters the Removing state while deregistering the instances in the group. When all instances are
        deregistered, then you can no longer describe the traffic source using the DescribeTrafficSources API call. The
        instances continue to run.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_traffic_sources(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTrafficSourceWithRawResponse:
        return self._with_raw_response


class TrafficSourceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_traffic_sources(
        self,
        body: ActionAttachTrafficSourcesRequest | ActionAttachTrafficSourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachTrafficSourcesErrorBody]:
        """Attaches one or more traffic sources to the specified Auto Scaling group. You can use any of the following as
        traffic sources for an Auto Scaling group: Application Load Balancer Classic Load Balancer Gateway Load Balancer
        Network Load Balancer VPC Lattice This operation is additive and does not detach existing traffic sources from
        the Auto Scaling group. After the operation completes, use the DescribeTrafficSources API to return details
        about the state of the attachments between traffic sources and your Auto Scaling group. To detach a traffic
        source from the Auto Scaling group, call the DetachTrafficSources API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachTrafficSources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachTrafficSourcesRequest | ActionAttachTrafficSourcesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_traffic_sources_error_mapper,
            request_options=request_options,
        )

    def describe_traffic_sources(
        self,
        body: ActionDescribeTrafficSourcesRequest | ActionDescribeTrafficSourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTrafficSourcesErrorBody]:
        """Gets information about the traffic sources for the specified Auto Scaling group. You can optionally provide a
        traffic source type. If you provide a traffic source type, then the results only include that traffic source
        type. If you do not provide a traffic source type, then the results include all the traffic sources for the
        specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrafficSources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrafficSourcesRequest | ActionDescribeTrafficSourcesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_traffic_sources_error_mapper,
            request_options=request_options,
        )

    def detach_traffic_sources(
        self,
        body: ActionDetachTrafficSourcesRequest | ActionDetachTrafficSourcesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachTrafficSourcesErrorBody]:
        """Detaches one or more traffic sources from the specified Auto Scaling group. When you detach a traffic source,
        it enters the Removing state while deregistering the instances in the group. When all instances are
        deregistered, then you can no longer describe the traffic source using the DescribeTrafficSources API call. The
        instances continue to run.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachTrafficSources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachTrafficSourcesRequest | ActionDetachTrafficSourcesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_traffic_sources_error_mapper,
            request_options=request_options,
        )


class AsyncTrafficSourceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_traffic_sources(
        self,
        body: ActionAttachTrafficSourcesRequest | ActionAttachTrafficSourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachTrafficSourcesErrorBody]:
        """Attaches one or more traffic sources to the specified Auto Scaling group. You can use any of the following as
        traffic sources for an Auto Scaling group: Application Load Balancer Classic Load Balancer Gateway Load Balancer
        Network Load Balancer VPC Lattice This operation is additive and does not detach existing traffic sources from
        the Auto Scaling group. After the operation completes, use the DescribeTrafficSources API to return details
        about the state of the attachments between traffic sources and your Auto Scaling group. To detach a traffic
        source from the Auto Scaling group, call the DetachTrafficSources API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachTrafficSources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachTrafficSourcesRequest | ActionAttachTrafficSourcesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_traffic_sources_error_mapper,
            request_options=request_options,
        )

    async def describe_traffic_sources(
        self,
        body: ActionDescribeTrafficSourcesRequest | ActionDescribeTrafficSourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTrafficSourcesErrorBody]:
        """Gets information about the traffic sources for the specified Auto Scaling group. You can optionally provide a
        traffic source type. If you provide a traffic source type, then the results only include that traffic source
        type. If you do not provide a traffic source type, then the results include all the traffic sources for the
        specified Auto Scaling group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrafficSources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrafficSourcesRequest | ActionDescribeTrafficSourcesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_traffic_sources_error_mapper,
            request_options=request_options,
        )

    async def detach_traffic_sources(
        self,
        body: ActionDetachTrafficSourcesRequest | ActionDetachTrafficSourcesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachTrafficSourcesErrorBody]:
        """Detaches one or more traffic sources from the specified Auto Scaling group. When you detach a traffic source,
        it enters the Removing state while deregistering the instances in the group. When all instances are
        deregistered, then you can no longer describe the traffic source using the DescribeTrafficSources API call. The
        instances continue to run.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachTrafficSources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachTrafficSourcesRequest | ActionDetachTrafficSourcesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_traffic_sources_error_mapper,
            request_options=request_options,
        )
