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
from ..errors.delete_policy_error import DeletePolicyErrorBody, delete_policy_error_mapper
from ..errors.describe_policies_error import DescribePoliciesErrorBody, describe_policies_error_mapper
from ..errors.execute_policy_error import ExecutePolicyErrorBody, execute_policy_error_mapper
from ..models.action_delete_policy_request import ActionDeletePolicyRequest, ActionDeletePolicyRequestDict
from ..models.action_describe_policies_request import ActionDescribePoliciesRequest, ActionDescribePoliciesRequestDict
from ..models.action_execute_policy_request import ActionExecutePolicyRequest, ActionExecutePolicyRequestDict
from ..server.server import Server


class Policy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolicyWithRawResponse(client, server, auth)

    def delete_policy(
        self,
        body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified scaling policy. Deleting either a step scaling policy or a simple scaling policy
        deletes the underlying alarm action, but does not delete the alarm, even if it no longer has an associated
        action. For more information, see Delete a scaling policy in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_policy(body, request_options=request_options))

    def describe_policies(
        self,
        body: ActionDescribePoliciesRequest | ActionDescribePoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the scaling policies in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_policies(body, request_options=request_options))

    def execute_policy(
        self,
        body: ActionExecutePolicyRequest | ActionExecutePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Executes the specified policy. This can be useful for testing the design of your scaling policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ScalingActivityInProgressFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.execute_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> PolicyWithRawResponse:
        return self._with_raw_response


class AsyncPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolicyWithRawResponse(client, server, auth)

    async def delete_policy(
        self,
        body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified scaling policy. Deleting either a step scaling policy or a simple scaling policy
        deletes the underlying alarm action, but does not delete the alarm, even if it no longer has an associated
        action. For more information, see Delete a scaling policy in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_policy(body, request_options=request_options))

    async def describe_policies(
        self,
        body: ActionDescribePoliciesRequest | ActionDescribePoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the scaling policies in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextToken ResourceContentionFault; ServiceLinkedRoleFailure ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_policies(body, request_options=request_options))

    async def execute_policy(
        self,
        body: ActionExecutePolicyRequest | ActionExecutePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Executes the specified policy. This can be useful for testing the design of your scaling policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceContentionFault ScalingActivityInProgressFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.execute_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPolicyWithRawResponse:
        return self._with_raw_response


class PolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_policy(
        self,
        body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePolicyErrorBody]:
        """Deletes the specified scaling policy. Deleting either a step scaling policy or a simple scaling policy
        deletes the underlying alarm action, but does not delete the alarm, even if it no longer has an associated
        action. For more information, see Delete a scaling policy in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeletePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeletePolicyRequest | ActionDeletePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_policy_error_mapper,
            request_options=request_options,
        )

    def describe_policies(
        self,
        body: ActionDescribePoliciesRequest | ActionDescribePoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePoliciesErrorBody]:
        """Gets information about the scaling policies in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribePolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribePoliciesRequest | ActionDescribePoliciesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_policies_error_mapper,
            request_options=request_options,
        )

    def execute_policy(
        self,
        body: ActionExecutePolicyRequest | ActionExecutePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecutePolicyErrorBody]:
        """Executes the specified policy. This can be useful for testing the design of your scaling policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExecutePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionExecutePolicyRequest | ActionExecutePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=execute_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_policy(
        self,
        body: ActionDeletePolicyRequest | ActionDeletePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePolicyErrorBody]:
        """Deletes the specified scaling policy. Deleting either a step scaling policy or a simple scaling policy
        deletes the underlying alarm action, but does not delete the alarm, even if it no longer has an associated
        action. For more information, see Delete a scaling policy in the Amazon EC2 Auto Scaling User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeletePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeletePolicyRequest | ActionDeletePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_policy_error_mapper,
            request_options=request_options,
        )

    async def describe_policies(
        self,
        body: ActionDescribePoliciesRequest | ActionDescribePoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePoliciesErrorBody]:
        """Gets information about the scaling policies in the account and Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribePolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribePoliciesRequest | ActionDescribePoliciesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_policies_error_mapper,
            request_options=request_options,
        )

    async def execute_policy(
        self,
        body: ActionExecutePolicyRequest | ActionExecutePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecutePolicyErrorBody]:
        """Executes the specified policy. This can be useful for testing the design of your scaling policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExecutePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionExecutePolicyRequest | ActionExecutePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=execute_policy_error_mapper,
            request_options=request_options,
        )
