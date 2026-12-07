from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.auto_scaling_group_api import AutoScalingGroupApi
from .apis.launch_configuration_api import LaunchConfigurationApi
from .apis.lifecycle_hook_api import LifecycleHookApi
from .apis.load_balancer import LoadBalancer
from .apis.load_balancer_target_group import LoadBalancerTargetGroup
from .apis.notification_configuration_api import NotificationConfigurationApi
from .apis.operations import Operations
from .apis.policy import Policy
from .apis.scaling_plan_api import ScalingPlanApi
from .apis.scheduled_action import ScheduledAction
from .apis.traffic_source import TrafficSource
from .apis.warm_pool import WarmPool
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEc2AutoScalingClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonEc2AutoScalingClient(BaseAmazonEc2AutoScalingClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def auto_scaling_group_api(self) -> AutoScalingGroupApi:
        return AutoScalingGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def launch_configuration_api(self) -> LaunchConfigurationApi:
        return LaunchConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def lifecycle_hook_api(self) -> LifecycleHookApi:
        return LifecycleHookApi(self._raw_client, self._server, self._auth)

    @cached_property
    def load_balancer(self) -> LoadBalancer:
        return LoadBalancer(self._raw_client, self._server, self._auth)

    @cached_property
    def load_balancer_target_group(self) -> LoadBalancerTargetGroup:
        return LoadBalancerTargetGroup(self._raw_client, self._server, self._auth)

    @cached_property
    def notification_configuration_api(self) -> NotificationConfigurationApi:
        return NotificationConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def policy(self) -> Policy:
        return Policy(self._raw_client, self._server, self._auth)

    @cached_property
    def scaling_plan_api(self) -> ScalingPlanApi:
        return ScalingPlanApi(self._raw_client, self._server, self._auth)

    @cached_property
    def scheduled_action(self) -> ScheduledAction:
        return ScheduledAction(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_source(self) -> TrafficSource:
        return TrafficSource(self._raw_client, self._server, self._auth)

    @cached_property
    def warm_pool(self) -> WarmPool:
        return WarmPool(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonEc2AutoScalingClient
