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
from ..errors.attach_load_balancers_error import AttachLoadBalancersErrorBody, attach_load_balancers_error_mapper
from ..errors.describe_load_balancers_error import DescribeLoadBalancersErrorBody, describe_load_balancers_error_mapper
from ..errors.detach_load_balancers_error import DetachLoadBalancersErrorBody, detach_load_balancers_error_mapper
from ..models.action_attach_load_balancers_request import (
    ActionAttachLoadBalancersRequest,
    ActionAttachLoadBalancersRequestDict,
)
from ..models.action_describe_load_balancers_request import (
    ActionDescribeLoadBalancersRequest,
    ActionDescribeLoadBalancersRequestDict,
)
from ..models.action_detach_load_balancers_request import (
    ActionDetachLoadBalancersRequest,
    ActionDetachLoadBalancersRequestDict,
)
from ..server.server import Server


class LoadBalancer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LoadBalancerWithRawResponse(client, server, auth)

    def attach_load_balancers(
        self,
        body: ActionAttachLoadBalancersRequest | ActionAttachLoadBalancersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by AttachTrafficSources, which can attach multiple traffic sources types. We
        recommend using AttachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        AttachLoadBalancers. You can use both the original AttachLoadBalancers API operation and AttachTrafficSources on
        the same Auto Scaling group. Attaches one or more Classic Load Balancers to the specified Auto Scaling group.
        Amazon EC2 Auto Scaling registers the running instances with these Classic Load Balancers. To describe the load
        balancers for an Auto Scaling group, call the DescribeLoadBalancers API. To detach a load balancer from the Auto
        Scaling group, call the DetachLoadBalancers API. This operation is additive and does not detach existing Classic
        Load Balancers or target groups from the Auto Scaling group. For more information, see Use Elastic Load
        Balancing to distribute traffic across the instances in your Auto Scaling group in the Amazon EC2 Auto Scaling
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceRefreshInProgressFault ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.attach_load_balancers(body, request_options=request_options))

    def describe_load_balancers(
        self,
        body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by DescribeTrafficSources, which can describe multiple traffic sources
        types. We recommend using DescribeTrafficSources to simplify how you manage traffic sources. However, we
        continue to support DescribeLoadBalancers. You can use both the original DescribeLoadBalancers API operation and
        DescribeTrafficSources on the same Auto Scaling group. Gets information about the load balancers for the
        specified Auto Scaling group. This operation describes only Classic Load Balancers. If you have Application Load
        Balancers, Network Load Balancers, or Gateway Load Balancers, use the DescribeLoadBalancerTargetGroups API
        instead. To determine the attachment status of the load balancer, use the State element in the response. When
        you attach a load balancer to an Auto Scaling group, the initial State value is Adding. The state transitions to
        Added after all Auto Scaling instances are registered with the load balancer. If Elastic Load Balancing health
        checks are enabled for the Auto Scaling group, the state transitions to InService after at least one Auto
        Scaling instance passes the health check. When the load balancer is in the InService state, Amazon EC2 Auto
        Scali

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_load_balancers(body, request_options=request_options))

    def detach_load_balancers(
        self,
        body: ActionDetachLoadBalancersRequest | ActionDetachLoadBalancersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by DetachTrafficSources, which can detach multiple traffic sources types. We
        recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        DetachLoadBalancers. You can use both the original DetachLoadBalancers API operation and DetachTrafficSources on
        the same Auto Scaling group. Detaches one or more Classic Load Balancers from the specified Auto Scaling group.
        This operation detaches only Classic Load Balancers. If you have Application Load Balancers, Network Load
        Balancers, or Gateway Load Balancers, use the DetachLoadBalancerTargetGroups API instead. When you detach a load
        balancer, it enters the Removing state while deregistering the instances in the group. When all instances are
        deregistered, then you can no longer describe the load balancer using the DescribeLoadBalancers API call. The
        instances remain running.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_load_balancers(body, request_options=request_options))

    @property
    def with_raw_response(self) -> LoadBalancerWithRawResponse:
        return self._with_raw_response


class AsyncLoadBalancer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLoadBalancerWithRawResponse(client, server, auth)

    async def attach_load_balancers(
        self,
        body: ActionAttachLoadBalancersRequest | ActionAttachLoadBalancersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by AttachTrafficSources, which can attach multiple traffic sources types. We
        recommend using AttachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        AttachLoadBalancers. You can use both the original AttachLoadBalancers API operation and AttachTrafficSources on
        the same Auto Scaling group. Attaches one or more Classic Load Balancers to the specified Auto Scaling group.
        Amazon EC2 Auto Scaling registers the running instances with these Classic Load Balancers. To describe the load
        balancers for an Auto Scaling group, call the DescribeLoadBalancers API. To detach a load balancer from the Auto
        Scaling group, call the DetachLoadBalancers API. This operation is additive and does not detach existing Classic
        Load Balancers or target groups from the Auto Scaling group. For more information, see Use Elastic Load
        Balancing to distribute traffic across the instances in your Auto Scaling group in the Amazon EC2 Auto Scaling
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceRefreshInProgressFault ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.attach_load_balancers(body, request_options=request_options))

    async def describe_load_balancers(
        self,
        body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by DescribeTrafficSources, which can describe multiple traffic sources
        types. We recommend using DescribeTrafficSources to simplify how you manage traffic sources. However, we
        continue to support DescribeLoadBalancers. You can use both the original DescribeLoadBalancers API operation and
        DescribeTrafficSources on the same Auto Scaling group. Gets information about the load balancers for the
        specified Auto Scaling group. This operation describes only Classic Load Balancers. If you have Application Load
        Balancers, Network Load Balancers, or Gateway Load Balancers, use the DescribeLoadBalancerTargetGroups API
        instead. To determine the attachment status of the load balancer, use the State element in the response. When
        you attach a load balancer to an Auto Scaling group, the initial State value is Adding. The state transitions to
        Added after all Auto Scaling instances are registered with the load balancer. If Elastic Load Balancing health
        checks are enabled for the Auto Scaling group, the state transitions to InService after at least one Auto
        Scaling instance passes the health check. When the load balancer is in the InService state, Amazon EC2 Auto
        Scali

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_load_balancers(body, request_options=request_options))

    async def detach_load_balancers(
        self,
        body: ActionDetachLoadBalancersRequest | ActionDetachLoadBalancersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API operation is superseded by DetachTrafficSources, which can detach multiple traffic sources types. We
        recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        DetachLoadBalancers. You can use both the original DetachLoadBalancers API operation and DetachTrafficSources on
        the same Auto Scaling group. Detaches one or more Classic Load Balancers from the specified Auto Scaling group.
        This operation detaches only Classic Load Balancers. If you have Application Load Balancers, Network Load
        Balancers, or Gateway Load Balancers, use the DetachLoadBalancerTargetGroups API instead. When you detach a load
        balancer, it enters the Removing state while deregistering the instances in the group. When all instances are
        deregistered, then you can no longer describe the load balancer using the DescribeLoadBalancers API call. The
        instances remain running.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_load_balancers(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLoadBalancerWithRawResponse:
        return self._with_raw_response


class LoadBalancerWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_load_balancers(
        self,
        body: ActionAttachLoadBalancersRequest | ActionAttachLoadBalancersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachLoadBalancersErrorBody]:
        """This API operation is superseded by AttachTrafficSources, which can attach multiple traffic sources types. We
        recommend using AttachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        AttachLoadBalancers. You can use both the original AttachLoadBalancers API operation and AttachTrafficSources on
        the same Auto Scaling group. Attaches one or more Classic Load Balancers to the specified Auto Scaling group.
        Amazon EC2 Auto Scaling registers the running instances with these Classic Load Balancers. To describe the load
        balancers for an Auto Scaling group, call the DescribeLoadBalancers API. To detach a load balancer from the Auto
        Scaling group, call the DetachLoadBalancers API. This operation is additive and does not detach existing Classic
        Load Balancers or target groups from the Auto Scaling group. For more information, see Use Elastic Load
        Balancing to distribute traffic across the instances in your Auto Scaling group in the Amazon EC2 Auto Scaling
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachLoadBalancers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachLoadBalancersRequest | ActionAttachLoadBalancersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_load_balancers_error_mapper,
            request_options=request_options,
        )

    def describe_load_balancers(
        self,
        body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancersErrorBody]:
        """This API operation is superseded by DescribeTrafficSources, which can describe multiple traffic sources
        types. We recommend using DescribeTrafficSources to simplify how you manage traffic sources. However, we
        continue to support DescribeLoadBalancers. You can use both the original DescribeLoadBalancers API operation and
        DescribeTrafficSources on the same Auto Scaling group. Gets information about the load balancers for the
        specified Auto Scaling group. This operation describes only Classic Load Balancers. If you have Application Load
        Balancers, Network Load Balancers, or Gateway Load Balancers, use the DescribeLoadBalancerTargetGroups API
        instead. To determine the attachment status of the load balancer, use the State element in the response. When
        you attach a load balancer to an Auto Scaling group, the initial State value is Adding. The state transitions to
        Added after all Auto Scaling instances are registered with the load balancer. If Elastic Load Balancing health
        checks are enabled for the Auto Scaling group, the state transitions to InService after at least one Auto
        Scaling instance passes the health check. When the load balancer is in the InService state, Amazon EC2 Auto
        Scali

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_load_balancers_error_mapper,
            request_options=request_options,
        )

    def detach_load_balancers(
        self,
        body: ActionDetachLoadBalancersRequest | ActionDetachLoadBalancersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachLoadBalancersErrorBody]:
        """This API operation is superseded by DetachTrafficSources, which can detach multiple traffic sources types. We
        recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        DetachLoadBalancers. You can use both the original DetachLoadBalancers API operation and DetachTrafficSources on
        the same Auto Scaling group. Detaches one or more Classic Load Balancers from the specified Auto Scaling group.
        This operation detaches only Classic Load Balancers. If you have Application Load Balancers, Network Load
        Balancers, or Gateway Load Balancers, use the DetachLoadBalancerTargetGroups API instead. When you detach a load
        balancer, it enters the Removing state while deregistering the instances in the group. When all instances are
        deregistered, then you can no longer describe the load balancer using the DescribeLoadBalancers API call. The
        instances remain running.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachLoadBalancers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachLoadBalancersRequest | ActionDetachLoadBalancersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_load_balancers_error_mapper,
            request_options=request_options,
        )


class AsyncLoadBalancerWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_load_balancers(
        self,
        body: ActionAttachLoadBalancersRequest | ActionAttachLoadBalancersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachLoadBalancersErrorBody]:
        """This API operation is superseded by AttachTrafficSources, which can attach multiple traffic sources types. We
        recommend using AttachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        AttachLoadBalancers. You can use both the original AttachLoadBalancers API operation and AttachTrafficSources on
        the same Auto Scaling group. Attaches one or more Classic Load Balancers to the specified Auto Scaling group.
        Amazon EC2 Auto Scaling registers the running instances with these Classic Load Balancers. To describe the load
        balancers for an Auto Scaling group, call the DescribeLoadBalancers API. To detach a load balancer from the Auto
        Scaling group, call the DetachLoadBalancers API. This operation is additive and does not detach existing Classic
        Load Balancers or target groups from the Auto Scaling group. For more information, see Use Elastic Load
        Balancing to distribute traffic across the instances in your Auto Scaling group in the Amazon EC2 Auto Scaling
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachLoadBalancers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachLoadBalancersRequest | ActionAttachLoadBalancersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_load_balancers_error_mapper,
            request_options=request_options,
        )

    async def describe_load_balancers(
        self,
        body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancersErrorBody]:
        """This API operation is superseded by DescribeTrafficSources, which can describe multiple traffic sources
        types. We recommend using DescribeTrafficSources to simplify how you manage traffic sources. However, we
        continue to support DescribeLoadBalancers. You can use both the original DescribeLoadBalancers API operation and
        DescribeTrafficSources on the same Auto Scaling group. Gets information about the load balancers for the
        specified Auto Scaling group. This operation describes only Classic Load Balancers. If you have Application Load
        Balancers, Network Load Balancers, or Gateway Load Balancers, use the DescribeLoadBalancerTargetGroups API
        instead. To determine the attachment status of the load balancer, use the State element in the response. When
        you attach a load balancer to an Auto Scaling group, the initial State value is Adding. The state transitions to
        Added after all Auto Scaling instances are registered with the load balancer. If Elastic Load Balancing health
        checks are enabled for the Auto Scaling group, the state transitions to InService after at least one Auto
        Scaling instance passes the health check. When the load balancer is in the InService state, Amazon EC2 Auto
        Scali

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_load_balancers_error_mapper,
            request_options=request_options,
        )

    async def detach_load_balancers(
        self,
        body: ActionDetachLoadBalancersRequest | ActionDetachLoadBalancersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachLoadBalancersErrorBody]:
        """This API operation is superseded by DetachTrafficSources, which can detach multiple traffic sources types. We
        recommend using DetachTrafficSources to simplify how you manage traffic sources. However, we continue to support
        DetachLoadBalancers. You can use both the original DetachLoadBalancers API operation and DetachTrafficSources on
        the same Auto Scaling group. Detaches one or more Classic Load Balancers from the specified Auto Scaling group.
        This operation detaches only Classic Load Balancers. If you have Application Load Balancers, Network Load
        Balancers, or Gateway Load Balancers, use the DetachLoadBalancerTargetGroups API instead. When you detach a load
        balancer, it enters the Removing state while deregistering the instances in the group. When all instances are
        deregistered, then you can no longer describe the load balancer using the DescribeLoadBalancers API call. The
        instances remain running.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachLoadBalancers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachLoadBalancersRequest | ActionDetachLoadBalancersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_load_balancers_error_mapper,
            request_options=request_options,
        )
