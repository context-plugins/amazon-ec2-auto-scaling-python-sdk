from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.auto_scaling_group_api import AsyncAutoScalingGroupApi
from .apis.launch_configuration_api import AsyncLaunchConfigurationApi
from .apis.lifecycle_hook_api import AsyncLifecycleHookApi
from .apis.load_balancer import AsyncLoadBalancer
from .apis.load_balancer_target_group import AsyncLoadBalancerTargetGroup
from .apis.notification_configuration_api import AsyncNotificationConfigurationApi
from .apis.operations import AsyncOperations
from .apis.policy import AsyncPolicy
from .apis.scaling_plan_api import AsyncScalingPlanApi
from .apis.scheduled_action import AsyncScheduledAction
from .apis.traffic_source import AsyncTrafficSource
from .apis.warm_pool import AsyncWarmPool
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEc2AutoScalingClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonEc2AutoScalingClient(BaseAmazonEc2AutoScalingClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonEc2AutoScalingClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_EC2_AUTO_SCALING_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def auto_scaling_group_api(self) -> AsyncAutoScalingGroupApi:
        return AsyncAutoScalingGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def launch_configuration_api(self) -> AsyncLaunchConfigurationApi:
        return AsyncLaunchConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def lifecycle_hook_api(self) -> AsyncLifecycleHookApi:
        return AsyncLifecycleHookApi(self._raw_client, self._server, self._auth)

    @cached_property
    def load_balancer(self) -> AsyncLoadBalancer:
        return AsyncLoadBalancer(self._raw_client, self._server, self._auth)

    @cached_property
    def load_balancer_target_group(self) -> AsyncLoadBalancerTargetGroup:
        return AsyncLoadBalancerTargetGroup(self._raw_client, self._server, self._auth)

    @cached_property
    def notification_configuration_api(self) -> AsyncNotificationConfigurationApi:
        return AsyncNotificationConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def policy(self) -> AsyncPolicy:
        return AsyncPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def scaling_plan_api(self) -> AsyncScalingPlanApi:
        return AsyncScalingPlanApi(self._raw_client, self._server, self._auth)

    @cached_property
    def scheduled_action(self) -> AsyncScheduledAction:
        return AsyncScheduledAction(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_source(self) -> AsyncTrafficSource:
        return AsyncTrafficSource(self._raw_client, self._server, self._auth)

    @cached_property
    def warm_pool(self) -> AsyncWarmPool:
        return AsyncWarmPool(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonEc2AutoScalingClient
