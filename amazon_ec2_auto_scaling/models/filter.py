from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Filter(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the filter. The valid values for Name depend on which API operation you're using with the filter.
    DescribeAutoScalingGroups Valid values for Name include the following: tag-key - Accepts tag keys. The results only
    include information about the Auto Scaling groups associated with these tag keys. tag-value - Accepts tag values.
    The results only include information about the Auto Scaling groups associated with these tag values. tag: - Accepts
    the key/value combination of the tag. Use the tag key in the filter name and the tag value as the filter value. The
    results only include informa"""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """One or more filter values. Filter values are case-sensitive. If you specify multiple values for a filter, the
    values are automatically logically joined with an OR, and the request returns all results that match any of the
    specified values. DescribeAutoScalingGroups example: Specify "tag:environment" for the filter name and
    "production,development" for the filter values to find Auto Scaling groups with the tag "environment=production" or
    "environment=development". DescribeScalingActivities example: Specify "Status" for the filter name and
    "Successful,Failed" for the filter values to find scalin"""


class FilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[list[str]]
