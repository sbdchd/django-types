from .base import run_pyright


def test_middleware_mixin_subclass() -> None:
    results = run_pyright(
        """\
from django.http import HttpRequest, HttpResponse
from django.utils.deprecation import MiddlewareMixin
from typing_extensions import assert_type

class TimingMiddleware(MiddlewareMixin):
    def __call__(self, request: HttpRequest) -> HttpResponse:
        return self.get_response(request)

def view(request: HttpRequest) -> HttpResponse: ...

middleware = TimingMiddleware(view)
assert_type(middleware.sync_capable, bool)
assert_type(middleware.async_capable, bool)
assert_type(middleware.async_mode, bool)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_middleware_mixin_requires_get_response() -> None:
    results = run_pyright(
        """\
from django.utils.deprecation import MiddlewareMixin

MiddlewareMixin()
MiddlewareMixin(None)
"""
    )
    assert [r.line for r in results if r.type == "error"] == [3, 4]


def test_removal_warnings() -> None:
    results = run_pyright(
        """\
import warnings

from django.utils.deprecation import (
    RemovedAfterNextVersionWarning,
    RemovedInDjango60Warning,
    RemovedInDjango61Warning,
    RemovedInNextVersionWarning,
)
from typing_extensions import assert_type

warnings.filterwarnings("ignore", category=RemovedInDjango60Warning)
warnings.filterwarnings("ignore", category=RemovedInDjango61Warning)
assert_type(RemovedInNextVersionWarning(), RemovedInDjango60Warning)
assert_type(RemovedAfterNextVersionWarning(), RemovedInDjango61Warning)
"""
    )
    assert [r for r in results if r.type == "error"] == []
