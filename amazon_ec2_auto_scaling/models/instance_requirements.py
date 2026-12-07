from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accelerator_count_request import AcceleratorCountRequest, AcceleratorCountRequestDict
from .accelerator_total_memory_mi_b_request import (
    AcceleratorTotalMemoryMiBRequest,
    AcceleratorTotalMemoryMiBRequestDict,
)
from .baseline_ebs_bandwidth_mbps_request import BaselineEbsBandwidthMbpsRequest, BaselineEbsBandwidthMbpsRequestDict
from .baseline_performance_factors_request import (
    BaselinePerformanceFactorsRequest,
    BaselinePerformanceFactorsRequestDict,
)
from .enums.accelerator_manufacturer import AcceleratorManufacturerOrStr
from .enums.accelerator_name import AcceleratorNameOrStr
from .enums.accelerator_type import AcceleratorTypeOrStr
from .enums.bare_metal import BareMetalOrStr
from .enums.burstable_performance import BurstablePerformanceOrStr
from .enums.cpu_manufacturer import CpuManufacturerOrStr
from .enums.instance_generation import InstanceGenerationOrStr
from .enums.local_storage import LocalStorageOrStr
from .enums.local_storage_type import LocalStorageTypeOrStr
from .memory_gi_b_per_v_cpu_request import MemoryGiBPerVCpuRequest, MemoryGiBPerVCpuRequestDict
from .memory_mi_b_request import MemoryMiBRequest, MemoryMiBRequestDict
from .network_bandwidth_gbps_request import NetworkBandwidthGbpsRequest, NetworkBandwidthGbpsRequestDict
from .network_interface_count_request import NetworkInterfaceCountRequest, NetworkInterfaceCountRequestDict
from .total_local_storage_gb_request import TotalLocalStorageGbRequest, TotalLocalStorageGbRequestDict
from .v_cpu_count_request import VCpuCountRequest, VCpuCountRequestDict


class InstanceRequirements(SdkBaseModel):
    v_cpu_count: VCpuCountRequest = Field(alias="VCpuCount")
    memory_mi_b: MemoryMiBRequest = Field(alias="MemoryMiB")
    cpu_manufacturers: Optional[list[CpuManufacturerOrStr]] = Field(default=UNSET, alias="CpuManufacturers")
    """Lists which specific CPU manufacturers to include. For instance types with Intel CPUs, specify intel. For
    instance types with AMD CPUs, specify amd. For instance types with Amazon Web Services CPUs, specify
    amazon-web-services. For instance types with Apple CPUs, specify apple. Don't confuse the CPU hardware manufacturer
    with the CPU hardware architecture. Instances will be launched with a compatible CPU architecture based on the
    Amazon Machine Image (AMI) that you specify in your launch template. Default: Any manufacturer"""

    memory_gi_b_per_v_cpu: Optional[MemoryGiBPerVCpuRequest] = Field(default=UNSET, alias="MemoryGiBPerVCpu")
    excluded_instance_types: Optional[list[str]] = Field(default=UNSET, alias="ExcludedInstanceTypes")
    """The instance types to exclude. You can use strings with one or more wild cards, represented by an asterisk (*),
    to exclude an instance family, type, size, or generation. The following are examples: m5.8xlarge, c5*.*, m5a.*, r*,
    *3*. For example, if you specify c5*, you are excluding the entire C5 instance family, which includes all C5a and
    C5n instance types. If you specify m5a.*, Amazon EC2 Auto Scaling will exclude all the M5a instance types, but not
    the M5n instance types. If you specify ExcludedInstanceTypes, you can't specify AllowedInstanceTypes. Default: No
    excluded instance types"""

    instance_generations: Optional[list[InstanceGenerationOrStr]] = Field(default=UNSET, alias="InstanceGenerations")
    """Indicates whether current or previous generation instance types are included. For current generation instance
    types, specify current. The current generation includes EC2 instance types currently recommended for use. This
    typically includes the latest two to three generations in each instance family. For more information, see Instance
    types in the Amazon EC2 User Guide. For previous generation instance types, specify previous. Default: Any current
    or previous generation"""

    spot_max_price_percentage_over_lowest_price: Optional[int] = Field(
        default=UNSET, alias="SpotMaxPricePercentageOverLowestPrice"
    )
    """[Price protection] The price protection threshold for Spot Instances, as a percentage higher than an identified
    Spot price. The identified Spot price is the price of the lowest priced current generation C, M, or R instance type
    with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the
    identified price is from either the lowest priced current generation instance types or, failing that, the lowest
    priced previous generation instance types that match your attributes. When Amazon EC2 Auto Scaling selects instance
    types with your attributes,"""

    max_spot_price_as_percentage_of_optimal_on_demand_price: Optional[int] = Field(
        default=UNSET, alias="MaxSpotPriceAsPercentageOfOptimalOnDemandPrice"
    )
    """[Price protection] The price protection threshold for Spot Instances, as a percentage of an identified On-Demand
    price. The identified On-Demand price is the price of the lowest priced current generation C, M, or R instance type
    with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the
    identified price is from either the lowest priced current generation instance types or, failing that, the lowest
    priced previous generation instance types that match your attributes. When Amazon EC2 Auto Scaling selects instance
    types with your attributes"""

    on_demand_max_price_percentage_over_lowest_price: Optional[int] = Field(
        default=UNSET, alias="OnDemandMaxPricePercentageOverLowestPrice"
    )
    """[Price protection] The price protection threshold for On-Demand Instances, as a percentage higher than an
    identified On-Demand price. The identified On-Demand price is the price of the lowest priced current generation C,
    M, or R instance type with your specified attributes. If no current generation C, M, or R instance type matches your
    attributes, then the identified price is from either the lowest priced current generation instance types or, failing
    that, the lowest priced previous generation instance types that match your attributes. When Amazon EC2 Auto Scaling
    selects instance types with y"""

    bare_metal: Optional[BareMetalOrStr] = Field(default=UNSET, alias="BareMetal")
    """Indicates whether bare metal instance types are included, excluded, or required. Default: excluded"""

    burstable_performance: Optional[BurstablePerformanceOrStr] = Field(default=UNSET, alias="BurstablePerformance")
    """Indicates whether burstable performance instance types are included, excluded, or required. For more information,
    see Burstable performance instances in the Amazon EC2 User Guide. Default: excluded"""

    require_hibernate_support: Optional[bool] = Field(default=UNSET, alias="RequireHibernateSupport")
    """Indicates whether instance types must provide On-Demand Instance hibernation support. Default: false"""

    network_interface_count: Optional[NetworkInterfaceCountRequest] = Field(
        default=UNSET, alias="NetworkInterfaceCount"
    )
    local_storage: Optional[LocalStorageOrStr] = Field(default=UNSET, alias="LocalStorage")
    """Indicates whether instance types with instance store volumes are included, excluded, or required. For more
    information, see Amazon EC2 instance store in the Amazon EC2 User Guide. Default: included"""

    local_storage_types: Optional[list[LocalStorageTypeOrStr]] = Field(default=UNSET, alias="LocalStorageTypes")
    """Indicates the type of local storage that is required. For instance types with hard disk drive (HDD) storage,
    specify hdd. For instance types with solid state drive (SSD) storage, specify ssd. Default: Any local storage
    type"""

    total_local_storage_gb: Optional[TotalLocalStorageGbRequest] = Field(default=UNSET, alias="TotalLocalStorageGB")
    baseline_ebs_bandwidth_mbps: Optional[BaselineEbsBandwidthMbpsRequest] = Field(
        default=UNSET, alias="BaselineEbsBandwidthMbps"
    )
    accelerator_types: Optional[list[AcceleratorTypeOrStr]] = Field(default=UNSET, alias="AcceleratorTypes")
    """Lists the accelerator types that must be on an instance type. For instance types with GPU accelerators, specify
    gpu. For instance types with FPGA accelerators, specify fpga. For instance types with inference accelerators,
    specify inference. Default: Any accelerator type"""

    accelerator_count: Optional[AcceleratorCountRequest] = Field(default=UNSET, alias="AcceleratorCount")
    accelerator_manufacturers: Optional[list[AcceleratorManufacturerOrStr]] = Field(
        default=UNSET, alias="AcceleratorManufacturers"
    )
    """Indicates whether instance types must have accelerators by specific manufacturers. For instance types with NVIDIA
    devices, specify nvidia. For instance types with AMD devices, specify amd. For instance types with Amazon Web
    Services devices, specify amazon-web-services. For instance types with Xilinx devices, specify xilinx. Default: Any
    manufacturer"""

    accelerator_names: Optional[list[AcceleratorNameOrStr]] = Field(default=UNSET, alias="AcceleratorNames")
    """Lists the accelerators that must be on an instance type. For instance types with NVIDIA A100 GPUs, specify a100.
    For instance types with NVIDIA V100 GPUs, specify v100. For instance types with NVIDIA K80 GPUs, specify k80. For
    instance types with NVIDIA T4 GPUs, specify t4. For instance types with NVIDIA M60 GPUs, specify m60. For instance
    types with AMD Radeon Pro V520 GPUs, specify radeon-pro-v520. For instance types with Xilinx VU9P FPGAs, specify
    vu9p. Default: Any accelerator"""

    accelerator_total_memory_mi_b: Optional[AcceleratorTotalMemoryMiBRequest] = Field(
        default=UNSET, alias="AcceleratorTotalMemoryMiB"
    )
    network_bandwidth_gbps: Optional[NetworkBandwidthGbpsRequest] = Field(default=UNSET, alias="NetworkBandwidthGbps")
    allowed_instance_types: Optional[list[str]] = Field(default=UNSET, alias="AllowedInstanceTypes")
    """The instance types to apply your specified attributes against. All other instance types are ignored, even if they
    match your specified attributes. You can use strings with one or more wild cards, represented by an asterisk (*), to
    allow an instance type, size, or generation. The following are examples: m5.8xlarge, c5*.*, m5a.*, r*, *3*. For
    example, if you specify c5*, Amazon EC2 Auto Scaling will allow the entire C5 instance family, which includes all
    C5a and C5n instance types. If you specify m5a.*, Amazon EC2 Auto Scaling will allow all the M5a instance types, but
    not the M5n instance types"""

    baseline_performance_factors: Optional[BaselinePerformanceFactorsRequest] = Field(
        default=UNSET, alias="BaselinePerformanceFactors"
    )


class InstanceRequirementsDict(TypedDict):
    v_cpu_count: VCpuCountRequestDict
    memory_mi_b: MemoryMiBRequestDict
    cpu_manufacturers: NotRequired[list[CpuManufacturerOrStr]]
    memory_gi_b_per_v_cpu: NotRequired[MemoryGiBPerVCpuRequestDict]
    excluded_instance_types: NotRequired[list[str]]
    instance_generations: NotRequired[list[InstanceGenerationOrStr]]
    spot_max_price_percentage_over_lowest_price: NotRequired[int]
    max_spot_price_as_percentage_of_optimal_on_demand_price: NotRequired[int]
    on_demand_max_price_percentage_over_lowest_price: NotRequired[int]
    bare_metal: NotRequired[BareMetalOrStr]
    burstable_performance: NotRequired[BurstablePerformanceOrStr]
    require_hibernate_support: NotRequired[bool]
    network_interface_count: NotRequired[NetworkInterfaceCountRequestDict]
    local_storage: NotRequired[LocalStorageOrStr]
    local_storage_types: NotRequired[list[LocalStorageTypeOrStr]]
    total_local_storage_gb: NotRequired[TotalLocalStorageGbRequestDict]
    baseline_ebs_bandwidth_mbps: NotRequired[BaselineEbsBandwidthMbpsRequestDict]
    accelerator_types: NotRequired[list[AcceleratorTypeOrStr]]
    accelerator_count: NotRequired[AcceleratorCountRequestDict]
    accelerator_manufacturers: NotRequired[list[AcceleratorManufacturerOrStr]]
    accelerator_names: NotRequired[list[AcceleratorNameOrStr]]
    accelerator_total_memory_mi_b: NotRequired[AcceleratorTotalMemoryMiBRequestDict]
    network_bandwidth_gbps: NotRequired[NetworkBandwidthGbpsRequestDict]
    allowed_instance_types: NotRequired[list[str]]
    baseline_performance_factors: NotRequired[BaselinePerformanceFactorsRequestDict]
