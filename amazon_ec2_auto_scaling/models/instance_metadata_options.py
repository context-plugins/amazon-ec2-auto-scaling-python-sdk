from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_endpoint import HttpEndpointOrStr
from .enums.http_tokens import HttpTokensOrStr


class InstanceMetadataOptions(SdkBaseModel):
    http_tokens: Optional[HttpTokensOrStr] = Field(default=UNSET, alias="HttpTokens")
    """The state of token usage for your instance metadata requests. If the parameter is not specified in the request,
    the default state is optional. If the state is optional, you can choose to retrieve instance metadata with or
    without a signed token header on your request. If you retrieve the IAM role credentials without a token, the version
    1.0 role credentials are returned. If you retrieve the IAM role credentials using a valid signed token, the version
    2.0 role credentials are returned. If the state is required, you must send a signed token header with any instance
    metadata retrieval requests. I"""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="HttpPutResponseHopLimit")
    """The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further
    instance metadata requests can travel. Default: 1"""

    http_endpoint: Optional[HttpEndpointOrStr] = Field(default=UNSET, alias="HttpEndpoint")
    """This parameter enables or disables the HTTP metadata endpoint on your instances. If the parameter is not
    specified, the default state is enabled. If you specify a value of disabled, you will not be able to access your
    instance metadata."""


class InstanceMetadataOptionsDict(TypedDict):
    http_tokens: NotRequired[HttpTokensOrStr]
    http_put_response_hop_limit: NotRequired[int]
    http_endpoint: NotRequired[HttpEndpointOrStr]
