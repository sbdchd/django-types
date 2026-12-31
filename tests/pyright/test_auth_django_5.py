from .base import run_pyright


def test_login_required_middleware() -> None:
    """A subclass sends API views to their own login page and leaves the rest to Django."""
    results = run_pyright(
        """\
from collections.abc import Callable
from typing import Any

from django.contrib.auth.middleware import LoginRequiredMiddleware
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from typing_extensions import assert_type

class ApiLoginMiddleware(LoginRequiredMiddleware):
    redirect_field_name = "return_to"

    def get_login_url(self, view_func: Callable[..., Any]) -> str:
        if view_func.__module__.startswith("api."):
            return "/api/login/"
        return super().get_login_url(view_func)

def view(request: HttpRequest) -> HttpResponse: ...

def check(request: HttpRequest) -> None:
    middleware = ApiLoginMiddleware(view)
    assert_type(middleware.process_view(request, view, (), {}), HttpResponseRedirect | None)
    assert_type(middleware.handle_no_permission(request, view), HttpResponseRedirect)
    assert_type(middleware.get_redirect_field_name(view), str)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_async_auth_middleware() -> None:
    results = run_pyright(
        """\
from django.contrib.auth.middleware import RemoteUserMiddleware, auser
from django.contrib.auth.models import AnonymousUser, User
from django.http import HttpRequest
from typing_extensions import assert_type

class ProxyUserMiddleware(RemoteUserMiddleware):
    async def aprocess_request(self, request: HttpRequest) -> None:
        assert_type(await auser(request), AnonymousUser | User)
        await super().aprocess_request(request)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_password_validator_error_message() -> None:
    """The documented way to change the message of a built-in validator."""
    results = run_pyright(
        """\
from django.contrib.auth.password_validation import MinimumLengthValidator

class ShortMessageValidator(MinimumLengthValidator):
    def get_error_message(self) -> str:
        return super().get_error_message().rstrip(".")
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_session_auth_fallback_hash() -> None:
    results = run_pyright(
        """\
from django.contrib.auth.models import AbstractUser
from typing_extensions import assert_type

def check(user: AbstractUser) -> None:
    for fallback in user.get_session_auth_fallback_hash():
        assert_type(fallback, str)
"""
    )
    assert [r for r in results if r.type == "error"] == []
