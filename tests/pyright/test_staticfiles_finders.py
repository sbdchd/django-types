from .base import run_pyright


def test_find_all() -> None:
    """Django 5.2 renamed the `all` argument to `find_all`, and deprecated `all`."""
    results = run_pyright(
        """\
from django.contrib.staticfiles import finders
from django.contrib.staticfiles.finders import BaseFinder
from typing_extensions import assert_type

def lookup(finder: BaseFinder, every: bool) -> None:
    assert_type(finders.find("css/base.css"), str | None)
    assert_type(finders.find("css/base.css", find_all=False), str | None)
    assert_type(finders.find("css/base.css", find_all=True), list[str])
    assert_type(finders.find("css/base.css", True), list[str])
    assert_type(finders.find("css/base.css", find_all=every), list[str] | str | None)
    assert_type(finders.find("css/base.css", all=True), list[str] | str | None)
    finder.find("css/base.css", find_all=True)
"""
    )
    assert [r for r in results if r.type == "error"] == []
