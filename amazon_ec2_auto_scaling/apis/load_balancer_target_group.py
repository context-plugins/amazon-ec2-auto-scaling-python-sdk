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
from ..errors.attach_load_balancer_target_groups_error import (
    AttachLoadBalancerTargetGroupsErrorBody,
    attach_load_balancer_target_groups_error_mapper,
)
from ..errors.describe_load_balancer_target_groups_error import (
    DescribeLoadBalancerTargetGroupsErrorBody,
    describe_load_balancer_target_groups_error_mapper,
)
from ..errors.detach_load_balancer_target_groups_error import (
    DetachLoadBalancerTargetGroupsErrorBody,
    detach_load_balancer_target_groups_error_mapper,
)
from ..models.action_attach_load_balancer_target_groups_request import (
    ActionAttachLoadBalancerTargetGroupsRequest,
    ActionAttachLoadBalancerTargetGroupsRequestDict,
)
from ..models.action_describe_load_balancer_target_groups_request import (
    ActionDescribeLoadBalancerTargetGroupsRequest,
    ActionDescribeLoadBalancerTargetGroupsRequestDict,
)
from ..models.action_detach_load_balancer_target_groups_request import (
    ActionDetachLoadBalancerTargetGroupsRequest,
    ActionDetachLoadBalancerTargetGroupsRequestDict,
)
from ..server.server import Server


class LoadBalancerTargetGroup:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LoadBalancerTargetGroupWithRawResponse(client, server, auth)

    def attach_load_balancer_target_groups(
        self,
        body: ActionAttachLoadBalancerTargetGroupsRequest | ActionAttachLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by AttachTrafficSources, which can attach multiple traffic sources types. We
        recommend using AttachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        AttachLoadBalancerTargetGroups. You can use both the original AttachLoadBalancerTargetGroups API operation and
        AttachTrafficSources on the same Auto Scaling group. Attaches one or more target groups to the specified Auto
        Scaling group. This operation is used with the following load balancer types: Application Load Balancer -
        Operates at the application layer (layer 7) and supports HTTP and HTTPS. Network Load Balancer - Operates at the
        transport layer (layer 4) and supports TCP, TLS, and UDP. Gateway Load Balancer - Operates at the network layer
        (layer 3). To describe the target groups for an Auto Scaling group, call the DescribeLoadBalancerTargetGroups
        API. To detach the target group from the Auto Scaling group, call the DetachLoadBalancerTargetGroups API. This
        operation is additive and does not detach existing target groups or Classic Load Balancers from the Auto Scaling
        group. For more information, see Use Elastic Load Balancing to distribute traffic across th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceRefreshInProgressFault ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.attach_load_balancer_target_groups(body, request_options=request_options))

    def describe_load_balancer_target_groups(
        self,
        body: ActionDescribeLoadBalancerTargetGroupsRequest | ActionDescribeLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by DescribeTrafficSources, which can describe multiple traffic sources
        types. We recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue
        to support DescribeLoadBalancerTargetGroups. You can use both the original DescribeLoadBalancerTargetGroups API
        operation and DescribeTrafficSources on the same Auto Scaling group. Gets information about the Elastic Load
        Balancing target groups for the specified Auto Scaling group. To determine the attachment status of the target
        group, use the State element in the response. When you attach a target group to an Auto Scaling group, the
        initial State value is Adding. The state transitions to Added after all Auto Scaling instances are registered
        with the target group. If Elastic Load Balancing health checks are enabled for the Auto Scaling group, the state
        transitions to InService after at least one Auto Scaling instance passes the health check. When the target group
        is in the InService state, Amazon EC2 Auto Scaling can terminate and replace any instances that are reported as
        unhealthy. If no registered instances pass the health checks, the target group doesn't enter the

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_load_balancer_target_groups(body, request_options=request_options)
        )

    def detach_load_balancer_target_groups(
        self,
        body: ActionDetachLoadBalancerTargetGroupsRequest | ActionDetachLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by DetachTrafficSources, which can detach multiple traffic sources types. We
        recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        DetachLoadBalancerTargetGroups. You can use both the original DetachLoadBalancerTargetGroups API operation and
        DetachTrafficSources on the same Auto Scaling group. Detaches one or more target groups from the specified Auto
        Scaling group. When you detach a target group, it enters the Removing state while deregistering the instances in
        the group. When all instances are deregistered, then you can no longer describe the target group using the
        DescribeLoadBalancerTargetGroups API call. The instances remain running. You can use this operation to detach
        target groups that were attached by using AttachLoadBalancerTargetGroups, but not for target groups that were
        attached by using AttachTrafficSources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_load_balancer_target_groups(body, request_options=request_options))

    @property
    def with_raw_response(self) -> LoadBalancerTargetGroupWithRawResponse:
        return self._with_raw_response


class AsyncLoadBalancerTargetGroup:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLoadBalancerTargetGroupWithRawResponse(client, server, auth)

    async def attach_load_balancer_target_groups(
        self,
        body: ActionAttachLoadBalancerTargetGroupsRequest | ActionAttachLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by AttachTrafficSources, which can attach multiple traffic sources types. We
        recommend using AttachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        AttachLoadBalancerTargetGroups. You can use both the original AttachLoadBalancerTargetGroups API operation and
        AttachTrafficSources on the same Auto Scaling group. Attaches one or more target groups to the specified Auto
        Scaling group. This operation is used with the following load balancer types: Application Load Balancer -
        Operates at the application layer (layer 7) and supports HTTP and HTTPS. Network Load Balancer - Operates at the
        transport layer (layer 4) and supports TCP, TLS, and UDP. Gateway Load Balancer - Operates at the network layer
        (layer 3). To describe the target groups for an Auto Scaling group, call the DescribeLoadBalancerTargetGroups
        API. To detach the target group from the Auto Scaling group, call the DetachLoadBalancerTargetGroups API. This
        operation is additive and does not detach existing target groups or Classic Load Balancers from the Auto Scaling
        group. For more information, see Use Elastic Load Balancing to distribute traffic across th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceRefreshInProgressFault ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.attach_load_balancer_target_groups(body, request_options=request_options)
        )

    async def describe_load_balancer_target_groups(
        self,
        body: ActionDescribeLoadBalancerTargetGroupsRequest | ActionDescribeLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by DescribeTrafficSources, which can describe multiple traffic sources
        types. We recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue
        to support DescribeLoadBalancerTargetGroups. You can use both the original DescribeLoadBalancerTargetGroups API
        operation and DescribeTrafficSources on the same Auto Scaling group. Gets information about the Elastic Load
        Balancing target groups for the specified Auto Scaling group. To determine the attachment status of the target
        group, use the State element in the response. When you attach a target group to an Auto Scaling group, the
        initial State value is Adding. The state transitions to Added after all Auto Scaling instances are registered
        with the target group. If Elastic Load Balancing health checks are enabled for the Auto Scaling group, the state
        transitions to InService after at least one Auto Scaling instance passes the health check. When the target group
        is in the InService state, Amazon EC2 Auto Scaling can terminate and replace any instances that are reported as
        unhealthy. If no registered instances pass the health checks, the target group doesn't enter the

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_load_balancer_target_groups(body, request_options=request_options)
        )

    async def detach_load_balancer_target_groups(
        self,
        body: ActionDetachLoadBalancerTargetGroupsRequest | ActionDetachLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by DetachTrafficSources, which can detach multiple traffic sources types. We
        recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        DetachLoadBalancerTargetGroups. You can use both the original DetachLoadBalancerTargetGroups API operation and
        DetachTrafficSources on the same Auto Scaling group. Detaches one or more target groups from the specified Auto
        Scaling group. When you detach a target group, it enters the Removing state while deregistering the instances in
        the group. When all instances are deregistered, then you can no longer describe the target group using the
        DescribeLoadBalancerTargetGroups API call. The instances remain running. You can use this operation to detach
        target groups that were attached by using AttachLoadBalancerTargetGroups, but not for target groups that were
        attached by using AttachTrafficSources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.detach_load_balancer_target_groups(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLoadBalancerTargetGroupWithRawResponse:
        return self._with_raw_response


class LoadBalancerTargetGroupWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_load_balancer_target_groups(
        self,
        body: ActionAttachLoadBalancerTargetGroupsRequest | ActionAttachLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachLoadBalancerTargetGroupsErrorBody]:
        """This API operation is superseded by AttachTrafficSources, which can attach multiple traffic sources types. We
        recommend using AttachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        AttachLoadBalancerTargetGroups. You can use both the original AttachLoadBalancerTargetGroups API operation and
        AttachTrafficSources on the same Auto Scaling group. Attaches one or more target groups to the specified Auto
        Scaling group. This operation is used with the following load balancer types: Application Load Balancer -
        Operates at the application layer (layer 7) and supports HTTP and HTTPS. Network Load Balancer - Operates at the
        transport layer (layer 4) and supports TCP, TLS, and UDP. Gateway Load Balancer - Operates at the network layer
        (layer 3). To describe the target groups for an Auto Scaling group, call the DescribeLoadBalancerTargetGroups
        API. To detach the target group from the Auto Scaling group, call the DetachLoadBalancerTargetGroups API. This
        operation is additive and does not detach existing target groups or Classic Load Balancers from the Auto Scaling
        group. For more information, see Use Elastic Load Balancing to distribute traffic across th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachLoadBalancerTargetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachLoadBalancerTargetGroupsRequest | ActionAttachLoadBalancerTargetGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_load_balancer_target_groups_error_mapper,
            request_options=request_options,
        )

    def describe_load_balancer_target_groups(
        self,
        body: ActionDescribeLoadBalancerTargetGroupsRequest | ActionDescribeLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancerTargetGroupsErrorBody]:
        """This API operation is superseded by DescribeTrafficSources, which can describe multiple traffic sources
        types. We recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue
        to support DescribeLoadBalancerTargetGroups. You can use both the original DescribeLoadBalancerTargetGroups API
        operation and DescribeTrafficSources on the same Auto Scaling group. Gets information about the Elastic Load
        Balancing target groups for the specified Auto Scaling group. To determine the attachment status of the target
        group, use the State element in the response. When you attach a target group to an Auto Scaling group, the
        initial State value is Adding. The state transitions to Added after all Auto Scaling instances are registered
        with the target group. If Elastic Load Balancing health checks are enabled for the Auto Scaling group, the state
        transitions to InService after at least one Auto Scaling instance passes the health check. When the target group
        is in the InService state, Amazon EC2 Auto Scaling can terminate and replace any instances that are reported as
        unhealthy. If no registered instances pass the health checks, the target group doesn't enter the

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancerTargetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeLoadBalancerTargetGroupsRequest | ActionDescribeLoadBalancerTargetGroupsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_load_balancer_target_groups_error_mapper,
            request_options=request_options,
        )

    def detach_load_balancer_target_groups(
        self,
        body: ActionDetachLoadBalancerTargetGroupsRequest | ActionDetachLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachLoadBalancerTargetGroupsErrorBody]:
        """This API operation is superseded by DetachTrafficSources, which can detach multiple traffic sources types. We
        recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        DetachLoadBalancerTargetGroups. You can use both the original DetachLoadBalancerTargetGroups API operation and
        DetachTrafficSources on the same Auto Scaling group. Detaches one or more target groups from the specified Auto
        Scaling group. When you detach a target group, it enters the Removing state while deregistering the instances in
        the group. When all instances are deregistered, then you can no longer describe the target group using the
        DescribeLoadBalancerTargetGroups API call. The instances remain running. You can use this operation to detach
        target groups that were attached by using AttachLoadBalancerTargetGroups, but not for target groups that were
        attached by using AttachTrafficSources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachLoadBalancerTargetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachLoadBalancerTargetGroupsRequest | ActionDetachLoadBalancerTargetGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_load_balancer_target_groups_error_mapper,
            request_options=request_options,
        )


class AsyncLoadBalancerTargetGroupWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_load_balancer_target_groups(
        self,
        body: ActionAttachLoadBalancerTargetGroupsRequest | ActionAttachLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachLoadBalancerTargetGroupsErrorBody]:
        """This API operation is superseded by AttachTrafficSources, which can attach multiple traffic sources types. We
        recommend using AttachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        AttachLoadBalancerTargetGroups. You can use both the original AttachLoadBalancerTargetGroups API operation and
        AttachTrafficSources on the same Auto Scaling group. Attaches one or more target groups to the specified Auto
        Scaling group. This operation is used with the following load balancer types: Application Load Balancer -
        Operates at the application layer (layer 7) and supports HTTP and HTTPS. Network Load Balancer - Operates at the
        transport layer (layer 4) and supports TCP, TLS, and UDP. Gateway Load Balancer - Operates at the network layer
        (layer 3). To describe the target groups for an Auto Scaling group, call the DescribeLoadBalancerTargetGroups
        API. To detach the target group from the Auto Scaling group, call the DetachLoadBalancerTargetGroups API. This
        operation is additive and does not detach existing target groups or Classic Load Balancers from the Auto Scaling
        group. For more information, see Use Elastic Load Balancing to distribute traffic across th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachLoadBalancerTargetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachLoadBalancerTargetGroupsRequest | ActionAttachLoadBalancerTargetGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_load_balancer_target_groups_error_mapper,
            request_options=request_options,
        )

    async def describe_load_balancer_target_groups(
        self,
        body: ActionDescribeLoadBalancerTargetGroupsRequest | ActionDescribeLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancerTargetGroupsErrorBody]:
        """This API operation is superseded by DescribeTrafficSources, which can describe multiple traffic sources
        types. We recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue
        to support DescribeLoadBalancerTargetGroups. You can use both the original DescribeLoadBalancerTargetGroups API
        operation and DescribeTrafficSources on the same Auto Scaling group. Gets information about the Elastic Load
        Balancing target groups for the specified Auto Scaling group. To determine the attachment status of the target
        group, use the State element in the response. When you attach a target group to an Auto Scaling group, the
        initial State value is Adding. The state transitions to Added after all Auto Scaling instances are registered
        with the target group. If Elastic Load Balancing health checks are enabled for the Auto Scaling group, the state
        transitions to InService after at least one Auto Scaling instance passes the health check. When the target group
        is in the InService state, Amazon EC2 Auto Scaling can terminate and replace any instances that are reported as
        unhealthy. If no registered instances pass the health checks, the target group doesn't enter the

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancerTargetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeLoadBalancerTargetGroupsRequest | ActionDescribeLoadBalancerTargetGroupsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_load_balancer_target_groups_error_mapper,
            request_options=request_options,
        )

    async def detach_load_balancer_target_groups(
        self,
        body: ActionDetachLoadBalancerTargetGroupsRequest | ActionDetachLoadBalancerTargetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachLoadBalancerTargetGroupsErrorBody]:
        """This API operation is superseded by DetachTrafficSources, which can detach multiple traffic sources types. We
        recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        DetachLoadBalancerTargetGroups. You can use both the original DetachLoadBalancerTargetGroups API operation and
        DetachTrafficSources on the same Auto Scaling group. Detaches one or more target groups from the specified Auto
        Scaling group. When you detach a target group, it enters the Removing state while deregistering the instances in
        the group. When all instances are deregistered, then you can no longer describe the target group using the
        DescribeLoadBalancerTargetGroups API call. The instances remain running. You can use this operation to detach
        target groups that were attached by using AttachLoadBalancerTargetGroups, but not for target groups that were
        attached by using AttachTrafficSources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachLoadBalancerTargetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachLoadBalancerTargetGroupsRequest | ActionDetachLoadBalancerTargetGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_load_balancer_target_groups_error_mapper,
            request_options=request_options,
        )
