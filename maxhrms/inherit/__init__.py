"""
maxhrms/inherit/

Extension infrastructure for Maxhrms — model field injection and CBV replacement.

Key public symbols re-exported here for convenience:

    from maxhrms.inherit import MaxhrmsViewInheritMixin   # view extension
    from maxhrms.inherit import MaxhrmsModelBase           # model metaclass
    from maxhrms.inherit import INJECTION_MAP              # migration routing
    from maxhrms.inherit import VIEW_REGISTRY              # registered views
"""

from maxhrms.inherit.extension_registry import INJECTION_MAP
from maxhrms.inherit.model_inherit import EXTENSION_REGISTRY, MaxhrmsModelBase
from maxhrms.inherit.view_inherit import MaxhrmsViewInheritMixin
from maxhrms.inherit.view_registry import VIEW_REGISTRY

__all__ = [
    "MaxhrmsViewInheritMixin",
    "MaxhrmsModelBase",
    "INJECTION_MAP",
    "EXTENSION_REGISTRY",
    "VIEW_REGISTRY",
]
