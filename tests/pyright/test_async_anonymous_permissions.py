from .base import run_pyright


def test_async_anonymous_permissions() -> None:
    results = run_pyright(
        """\
from django.contrib.auth.models import AnonymousUser, User
from typing_extensions import assert_type

async def check(user: User | AnonymousUser) -> None:
    assert_type(await user.aget_user_permissions(), set[str])
    assert_type(await user.aget_group_permissions(), set[str])
    assert_type(await user.aget_all_permissions(), set[str])
    assert_type(await user.ahas_perm("app.edit"), bool)
    assert_type(await user.ahas_perms(["app.edit"]), bool)
    assert_type(await user.ahas_module_perms("app"), bool)
"""
    )
    assert [r for r in results if r.type == "error"] == []
