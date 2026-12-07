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
from ..errors.create_auto_scaling_group_error import (
    CreateAutoScalingGroupErrorBody,
    create_auto_scaling_group_error_mapper,
)
from ..errors.delete_auto_scaling_group_error import (
    DeleteAutoScalingGroupErrorBody,
    delete_auto_scaling_group_error_mapper,
)
from ..errors.describe_auto_scaling_groups_error import (
    DescribeAutoScalingGroupsErrorBody,
    describe_auto_scaling_groups_error_mapper,
)
from ..errors.update_auto_scaling_group_error import (
    UpdateAutoScalingGroupErrorBody,
    update_auto_scaling_group_error_mapper,
)
from ..models.action_create_auto_scaling_group_request import (
    ActionCreateAutoScalingGroupRequest,
    ActionCreateAutoScalingGroupRequestDict,
)
from ..models.action_delete_auto_scaling_group_request import (
    ActionDeleteAutoScalingGroupRequest,
    ActionDeleteAutoScalingGroupRequestDict,
)
from ..models.action_describe_auto_scaling_groups_request import (
    ActionDescribeAutoScalingGroupsRequest,
    ActionDescribeAutoScalingGroupsRequestDict,
)
from ..models.action_update_auto_scaling_group_request import (
    ActionUpdateAutoScalingGroupRequest,
    ActionUpdateAutoScalingGroupRequestDict,
)
from ..server.server import Server


class AutoScalingGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AutoScalingGroupApiWithRawResponse(client, server, auth)

    def create_auto_scaling_group(
        self,
        body: ActionCreateAutoScalingGroupRequest | ActionCreateAutoScalingGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """We strongly recommend using a launch template when calling this operation to ensure full functionality for
        Amazon EC2 Auto Scaling and Amazon EC2. Creates an Auto Scaling group with the specified name and attributes. If
        you exceed your maximum limit of Auto Scaling groups, the call fails. To query this limit, call the
        DescribeAccountLimits API. For information about updating this limit, see Quotas for Amazon EC2 Auto Scaling in
        the Amazon EC2 Auto Scaling User Guide. If you're new to Amazon EC2 Auto Scaling, see the introductory tutorials
        in Get started with Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. Every Auto Scaling group
        has three size properties (DesiredCapacity, MaxSize, and MinSize). Usually, you set these sizes based on a
        specific number of instances. However, if you configure a mixed instances policy that defines weights for the
        instance types, you must specify these sizes with the same units that you use for weighting instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsFault; LimitExceededFault ResourceContentionFault; ServiceLinkedRoleFailure ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.create_auto_scaling_group(body, request_options=request_options))

    def delete_auto_scaling_group(
        self,
        body: ActionDeleteAutoScalingGroupRequest | ActionDeleteAutoScalingGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Auto Scaling group. If the group has instances or scaling activities in progress, you
        must specify the option to force the deletion in order for it to succeed. The force delete operation will also
        terminate the EC2 instances. If the group has a warm pool, the force delete option also deletes the warm pool.
        To remove instances from the Auto Scaling group before deleting it, call the DetachInstances API with the list
        of instances and the option to decrement the desired capacity. This ensures that Amazon EC2 Auto Scaling does
        not launch replacement instances. To terminate all instances before deleting the Auto Scaling group, call the
        UpdateAutoScalingGroup API and set the minimum size and desired capacity of the Auto Scaling group to zero. If
        the group has scaling policies, deleting the group deletes the policies, the underlying alarm actions, and any
        alarm that no longer has an associated action. For more information, see Delete your Auto Scaling infrastructure
        in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ResourceInUseFault; ScalingActivityInProgressFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_auto_scaling_group(body, request_options=request_options))

    def describe_auto_scaling_groups(
        self,
        body: ActionDescribeAutoScalingGroupsRequest | ActionDescribeAutoScalingGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the Auto Scaling groups in the account and Region. If you specify Auto Scaling group
        names, the output includes information for only the specified Auto Scaling groups. If you specify filters, the
        output includes information for only those Auto Scaling groups that meet the filter criteria. If you do not
        specify group names or filters, the output includes information for all Auto Scaling groups. This operation also
        returns information about instances in Auto Scaling groups. To retrieve information about the instances in a
        warm pool, you must call the DescribeWarmPool API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_auto_scaling_groups(body, request_options=request_options))

    def update_auto_scaling_group(
        self,
        body: ActionUpdateAutoScalingGroupRequest | ActionUpdateAutoScalingGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """We strongly recommend that all Auto Scaling groups use launch templates to ensure full functionality for
        Amazon EC2 Auto Scaling and Amazon EC2. Updates the configuration for the specified Auto Scaling group. To
        update an Auto Scaling group, specify the name of the group and the property that you want to change. Any
        properties that you don't specify are not changed by this update request. The new settings take effect on any
        scaling activities after this call returns. If you associate a new launch configuration or template with an Auto
        Scaling group, all new instances will get the updated configuration. Existing instances continue to run with the
        configuration that they were originally launched with. When you update a group to specify a mixed instances
        policy instead of a launch configuration or template, existing instances may be replaced to match the new
        purchasing options that you specified in the policy. For example, if the group currently has 100% On-Demand
        capacity and the policy specifies 50% Spot capacity, this means that half of your instances will be gradually
        terminated and relaunched as Spot Instances. When replacing instances, Amazon EC2 Auto Scaling launches new
        instan

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault; ServiceLinkedRoleFailure ScalingActivityInProgressFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_auto_scaling_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AutoScalingGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncAutoScalingGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAutoScalingGroupApiWithRawResponse(client, server, auth)

    async def create_auto_scaling_group(
        self,
        body: ActionCreateAutoScalingGroupRequest | ActionCreateAutoScalingGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """We strongly recommend using a launch template when calling this operation to ensure full functionality for
        Amazon EC2 Auto Scaling and Amazon EC2. Creates an Auto Scaling group with the specified name and attributes. If
        you exceed your maximum limit of Auto Scaling groups, the call fails. To query this limit, call the
        DescribeAccountLimits API. For information about updating this limit, see Quotas for Amazon EC2 Auto Scaling in
        the Amazon EC2 Auto Scaling User Guide. If you're new to Amazon EC2 Auto Scaling, see the introductory tutorials
        in Get started with Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. Every Auto Scaling group
        has three size properties (DesiredCapacity, MaxSize, and MinSize). Usually, you set these sizes based on a
        specific number of instances. However, if you configure a mixed instances policy that defines weights for the
        instance types, you must specify these sizes with the same units that you use for weighting instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsFault; LimitExceededFault ResourceContentionFault; ServiceLinkedRoleFailure ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.create_auto_scaling_group(body, request_options=request_options))

    async def delete_auto_scaling_group(
        self,
        body: ActionDeleteAutoScalingGroupRequest | ActionDeleteAutoScalingGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Auto Scaling group. If the group has instances or scaling activities in progress, you
        must specify the option to force the deletion in order for it to succeed. The force delete operation will also
        terminate the EC2 instances. If the group has a warm pool, the force delete option also deletes the warm pool.
        To remove instances from the Auto Scaling group before deleting it, call the DetachInstances API with the list
        of instances and the option to decrement the desired capacity. This ensures that Amazon EC2 Auto Scaling does
        not launch replacement instances. To terminate all instances before deleting the Auto Scaling group, call the
        UpdateAutoScalingGroup API and set the minimum size and desired capacity of the Auto Scaling group to zero. If
        the group has scaling policies, deleting the group deletes the policies, the underlying alarm actions, and any
        alarm that no longer has an associated action. For more information, see Delete your Auto Scaling infrastructure
        in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ResourceInUseFault; ScalingActivityInProgressFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_auto_scaling_group(body, request_options=request_options))

    async def describe_auto_scaling_groups(
        self,
        body: ActionDescribeAutoScalingGroupsRequest | ActionDescribeAutoScalingGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the Auto Scaling groups in the account and Region. If you specify Auto Scaling group
        names, the output includes information for only the specified Auto Scaling groups. If you specify filters, the
        output includes information for only those Auto Scaling groups that meet the filter criteria. If you do not
        specify group names or filters, the output includes information for all Auto Scaling groups. This operation also
        returns information about instances in Auto Scaling groups. To retrieve information about the instances in a
        warm pool, you must call the DescribeWarmPool API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_auto_scaling_groups(body, request_options=request_options))

    async def update_auto_scaling_group(
        self,
        body: ActionUpdateAutoScalingGroupRequest | ActionUpdateAutoScalingGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """We strongly recommend that all Auto Scaling groups use launch templates to ensure full functionality for
        Amazon EC2 Auto Scaling and Amazon EC2. Updates the configuration for the specified Auto Scaling group. To
        update an Auto Scaling group, specify the name of the group and the property that you want to change. Any
        properties that you don't specify are not changed by this update request. The new settings take effect on any
        scaling activities after this call returns. If you associate a new launch configuration or template with an Auto
        Scaling group, all new instances will get the updated configuration. Existing instances continue to run with the
        configuration that they were originally launched with. When you update a group to specify a mixed instances
        policy instead of a launch configuration or template, existing instances may be replaced to match the new
        purchasing options that you specified in the policy. For example, if the group currently has 100% On-Demand
        capacity and the policy specifies 50% Spot capacity, this means that half of your instances will be gradually
        terminated and relaunched as Spot Instances. When replacing instances, Amazon EC2 Auto Scaling launches new
        instan

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault; ServiceLinkedRoleFailure ScalingActivityInProgressFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_auto_scaling_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAutoScalingGroupApiWithRawResponse:
        return self._with_raw_response


class AutoScalingGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_auto_scaling_group(
        self,
        body: ActionCreateAutoScalingGroupRequest | ActionCreateAutoScalingGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAutoScalingGroupErrorBody]:
        """We strongly recommend using a launch template when calling this operation to ensure full functionality for
        Amazon EC2 Auto Scaling and Amazon EC2. Creates an Auto Scaling group with the specified name and attributes. If
        you exceed your maximum limit of Auto Scaling groups, the call fails. To query this limit, call the
        DescribeAccountLimits API. For information about updating this limit, see Quotas for Amazon EC2 Auto Scaling in
        the Amazon EC2 Auto Scaling User Guide. If you're new to Amazon EC2 Auto Scaling, see the introductory tutorials
        in Get started with Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. Every Auto Scaling group
        has three size properties (DesiredCapacity, MaxSize, and MinSize). Usually, you set these sizes based on a
        specific number of instances. However, if you configure a mixed instances policy that defines weights for the
        instance types, you must specify these sizes with the same units that you use for weighting instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateAutoScalingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateAutoScalingGroupRequest | ActionCreateAutoScalingGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_auto_scaling_group_error_mapper,
            request_options=request_options,
        )

    def delete_auto_scaling_group(
        self,
        body: ActionDeleteAutoScalingGroupRequest | ActionDeleteAutoScalingGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAutoScalingGroupErrorBody]:
        """Deletes the specified Auto Scaling group. If the group has instances or scaling activities in progress, you
        must specify the option to force the deletion in order for it to succeed. The force delete operation will also
        terminate the EC2 instances. If the group has a warm pool, the force delete option also deletes the warm pool.
        To remove instances from the Auto Scaling group before deleting it, call the DetachInstances API with the list
        of instances and the option to decrement the desired capacity. This ensures that Amazon EC2 Auto Scaling does
        not launch replacement instances. To terminate all instances before deleting the Auto Scaling group, call the
        UpdateAutoScalingGroup API and set the minimum size and desired capacity of the Auto Scaling group to zero. If
        the group has scaling policies, deleting the group deletes the policies, the underlying alarm actions, and any
        alarm that no longer has an associated action. For more information, see Delete your Auto Scaling infrastructure
        in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteAutoScalingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteAutoScalingGroupRequest | ActionDeleteAutoScalingGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_auto_scaling_group_error_mapper,
            request_options=request_options,
        )

    def describe_auto_scaling_groups(
        self,
        body: ActionDescribeAutoScalingGroupsRequest | ActionDescribeAutoScalingGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAutoScalingGroupsErrorBody]:
        """Gets information about the Auto Scaling groups in the account and Region. If you specify Auto Scaling group
        names, the output includes information for only the specified Auto Scaling groups. If you specify filters, the
        output includes information for only those Auto Scaling groups that meet the filter criteria. If you do not
        specify group names or filters, the output includes information for all Auto Scaling groups. This operation also
        returns information about instances in Auto Scaling groups. To retrieve information about the instances in a
        warm pool, you must call the DescribeWarmPool API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAutoScalingGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAutoScalingGroupsRequest | ActionDescribeAutoScalingGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_auto_scaling_groups_error_mapper,
            request_options=request_options,
        )

    def update_auto_scaling_group(
        self,
        body: ActionUpdateAutoScalingGroupRequest | ActionUpdateAutoScalingGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAutoScalingGroupErrorBody]:
        """We strongly recommend that all Auto Scaling groups use launch templates to ensure full functionality for
        Amazon EC2 Auto Scaling and Amazon EC2. Updates the configuration for the specified Auto Scaling group. To
        update an Auto Scaling group, specify the name of the group and the property that you want to change. Any
        properties that you don't specify are not changed by this update request. The new settings take effect on any
        scaling activities after this call returns. If you associate a new launch configuration or template with an Auto
        Scaling group, all new instances will get the updated configuration. Existing instances continue to run with the
        configuration that they were originally launched with. When you update a group to specify a mixed instances
        policy instead of a launch configuration or template, existing instances may be replaced to match the new
        purchasing options that you specified in the policy. For example, if the group currently has 100% On-Demand
        capacity and the policy specifies 50% Spot capacity, this means that half of your instances will be gradually
        terminated and relaunched as Spot Instances. When replacing instances, Amazon EC2 Auto Scaling launches new
        instan

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateAutoScalingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateAutoScalingGroupRequest | ActionUpdateAutoScalingGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_auto_scaling_group_error_mapper,
            request_options=request_options,
        )


class AsyncAutoScalingGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_auto_scaling_group(
        self,
        body: ActionCreateAutoScalingGroupRequest | ActionCreateAutoScalingGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAutoScalingGroupErrorBody]:
        """We strongly recommend using a launch template when calling this operation to ensure full functionality for
        Amazon EC2 Auto Scaling and Amazon EC2. Creates an Auto Scaling group with the specified name and attributes. If
        you exceed your maximum limit of Auto Scaling groups, the call fails. To query this limit, call the
        DescribeAccountLimits API. For information about updating this limit, see Quotas for Amazon EC2 Auto Scaling in
        the Amazon EC2 Auto Scaling User Guide. If you're new to Amazon EC2 Auto Scaling, see the introductory tutorials
        in Get started with Amazon EC2 Auto Scaling in the Amazon EC2 Auto Scaling User Guide. Every Auto Scaling group
        has three size properties (DesiredCapacity, MaxSize, and MinSize). Usually, you set these sizes based on a
        specific number of instances. However, if you configure a mixed instances policy that defines weights for the
        instance types, you must specify these sizes with the same units that you use for weighting instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateAutoScalingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateAutoScalingGroupRequest | ActionCreateAutoScalingGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_auto_scaling_group_error_mapper,
            request_options=request_options,
        )

    async def delete_auto_scaling_group(
        self,
        body: ActionDeleteAutoScalingGroupRequest | ActionDeleteAutoScalingGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAutoScalingGroupErrorBody]:
        """Deletes the specified Auto Scaling group. If the group has instances or scaling activities in progress, you
        must specify the option to force the deletion in order for it to succeed. The force delete operation will also
        terminate the EC2 instances. If the group has a warm pool, the force delete option also deletes the warm pool.
        To remove instances from the Auto Scaling group before deleting it, call the DetachInstances API with the list
        of instances and the option to decrement the desired capacity. This ensures that Amazon EC2 Auto Scaling does
        not launch replacement instances. To terminate all instances before deleting the Auto Scaling group, call the
        UpdateAutoScalingGroup API and set the minimum size and desired capacity of the Auto Scaling group to zero. If
        the group has scaling policies, deleting the group deletes the policies, the underlying alarm actions, and any
        alarm that no longer has an associated action. For more information, see Delete your Auto Scaling infrastructure
        in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteAutoScalingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteAutoScalingGroupRequest | ActionDeleteAutoScalingGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_auto_scaling_group_error_mapper,
            request_options=request_options,
        )

    async def describe_auto_scaling_groups(
        self,
        body: ActionDescribeAutoScalingGroupsRequest | ActionDescribeAutoScalingGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAutoScalingGroupsErrorBody]:
        """Gets information about the Auto Scaling groups in the account and Region. If you specify Auto Scaling group
        names, the output includes information for only the specified Auto Scaling groups. If you specify filters, the
        output includes information for only those Auto Scaling groups that meet the filter criteria. If you do not
        specify group names or filters, the output includes information for all Auto Scaling groups. This operation also
        returns information about instances in Auto Scaling groups. To retrieve information about the instances in a
        warm pool, you must call the DescribeWarmPool API.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAutoScalingGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAutoScalingGroupsRequest | ActionDescribeAutoScalingGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_auto_scaling_groups_error_mapper,
            request_options=request_options,
        )

    async def update_auto_scaling_group(
        self,
        body: ActionUpdateAutoScalingGroupRequest | ActionUpdateAutoScalingGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAutoScalingGroupErrorBody]:
        """We strongly recommend that all Auto Scaling groups use launch templates to ensure full functionality for
        Amazon EC2 Auto Scaling and Amazon EC2. Updates the configuration for the specified Auto Scaling group. To
        update an Auto Scaling group, specify the name of the group and the property that you want to change. Any
        properties that you don't specify are not changed by this update request. The new settings take effect on any
        scaling activities after this call returns. If you associate a new launch configuration or template with an Auto
        Scaling group, all new instances will get the updated configuration. Existing instances continue to run with the
        configuration that they were originally launched with. When you update a group to specify a mixed instances
        policy instead of a launch configuration or template, existing instances may be replaced to match the new
        purchasing options that you specified in the policy. For example, if the group currently has 100% On-Demand
        capacity and the policy specifies 50% Spot capacity, this means that half of your instances will be gradually
        terminated and relaunched as Spot Instances. When replacing instances, Amazon EC2 Auto Scaling launches new
        instan

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateAutoScalingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateAutoScalingGroupRequest | ActionUpdateAutoScalingGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_auto_scaling_group_error_mapper,
            request_options=request_options,
        )
