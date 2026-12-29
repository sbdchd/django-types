from .base import run_pyright


def test_async_auth_functions() -> None:
    """An async view logs out, reads the user and keeps the session after a password change."""
    results = run_pyright(
        """\
from django.contrib.auth import aget_user, alogout, aupdate_session_auth_hash
from django.contrib.auth.models import AbstractUser, AnonymousUser
from django.http import HttpRequest
from typing_extensions import assert_type

async def view(request: HttpRequest, user: AbstractUser) -> None:
    assert_type(await aget_user(request), AbstractUser | AnonymousUser)
    assert_type(await user.acheck_password("secret"), bool)
    await aupdate_session_auth_hash(request, user)
    await alogout(request)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_acheck_password_setter_is_async() -> None:
    """Django awaits the setter, so a sync one fails when the hash needs an upgrade."""
    results = run_pyright(
        """\
from django.contrib.auth.hashers import acheck_password

async def save(raw_password: str) -> None: ...
def save_sync(raw_password: str) -> None: ...

async def check(encoded: str) -> None:
    await acheck_password("secret", encoded, save)
    await acheck_password("secret", encoded, save_sync)
"""
    )
    errors = [r for r in results if r.type == "error"]
    assert [r.line for r in errors] == [8]
