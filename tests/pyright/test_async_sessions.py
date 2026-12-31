from .base import run_pyright


def test_async_session_methods() -> None:
    """An async view reads, updates, inspects, cycles and flushes request.session."""
    results = run_pyright(
        """\
from collections.abc import KeysView
from django.http import HttpRequest
from typing_extensions import assert_type

async def view(request: HttpRequest) -> None:
    await request.session.aget("key")
    await request.session.aset("key", "value")
    await request.session.apop("key", None)
    await request.session.asetdefault("key", "default")
    await request.session.aupdate({"key": "value"})
    assert_type(await request.session.ahas_key("key"), bool)
    assert_type(await request.session.akeys(), KeysView[str])
    assert_type(await request.session.aget_expiry_age(), int)
    await request.session.aflush()
    await request.session.acycle_key()
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_aset_requires_value() -> None:
    """SessionBase.aset requires both key and value."""
    results = run_pyright(
        """\
from django.http import HttpRequest

async def view(request: HttpRequest) -> None:
    await request.session.aset("key")
"""
    )
    errors = [r for r in results if r.type == "error"]
    assert [r.line for r in errors] == [4]
