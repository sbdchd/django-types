from collections.abc import Callable
from typing import Any, TypeAlias

from django.http.request import HttpRequest
from django.http.response import HttpResponse

class RemovedInDjango60Warning(DeprecationWarning): ...
class RemovedInDjango61Warning(PendingDeprecationWarning): ...

RemovedInNextVersionWarning = RemovedInDjango60Warning
RemovedAfterNextVersionWarning = RemovedInDjango61Warning

class warn_about_renamed_method:
    class_name: str = ...
    old_method_name: str = ...
    new_method_name: str = ...
    deprecation_warning: type[DeprecationWarning] = ...
    def __init__(
        self,
        class_name: str,
        old_method_name: str,
        new_method_name: str,
        deprecation_warning: type[DeprecationWarning],
    ) -> None: ...
    def __call__(self, f: Callable[..., Any]) -> Callable[..., Any]: ...

class RenameMethodsBase(type):
    renamed_methods: Any = ...
    def __new__(cls, name: Any, bases: Any, attrs: Any) -> Any: ...

class DeprecationInstanceCheck(type):
    alternative: str
    deprecation_warning: type[Warning]
    def __instancecheck__(self, instance: Any) -> Any: ...

GetResponseCallable: TypeAlias = Callable[[HttpRequest], HttpResponse]

class MiddlewareMixin:
    sync_capable: bool
    async_capable: bool
    get_response: GetResponseCallable
    async_mode: bool
    def __init__(self, get_response: GetResponseCallable) -> None: ...
    def __call__(self, request: HttpRequest) -> HttpResponse: ...
