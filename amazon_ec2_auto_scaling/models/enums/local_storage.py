from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocalStorage(str, Enum):
    """Indicates whether instance types with instance store volumes are included, excluded, or required. For more
    information, see Amazon EC2 instance store in the Amazon EC2 User Guide. Default: included"""

    INCLUDED = "included"
    EXCLUDED = "excluded"
    REQUIRED = "required"

    __str__ = str.__str__


LocalStorageOrStr: TypeAlias = Annotated[LocalStorage | str, open_enum_validator(LocalStorage)]
