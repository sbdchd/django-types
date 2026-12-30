from .base import run_pyright


def test_elided_page_range() -> None:
    """A template tag lists the page numbers with an ellipsis for the ones left out."""
    results = run_pyright(
        """\
from django.core.paginator import Page, Paginator
from django.utils.translation import gettext_lazy as _

class ShortPaginator(Paginator):
    ELLIPSIS = _("...")

def pages(page: Page) -> list[str]:
    paginator = page.paginator
    numbers = paginator.get_elided_page_range(page.number, on_each_side=2, on_ends=1)
    return ["gap" if number == paginator.ELLIPSIS else str(number) for number in numbers]

Paginator([1, 2, 3], 2).get_elided_page_range(1, 2)
"""
    )
    errors = [r for r in results if r.type == "error"]
    assert [r.line for r in errors] == [12]


def test_error_messages_and_iteration() -> None:
    """Django 5.0 lets a view word the page errors, and a paginator iterates over its pages."""
    results = run_pyright(
        """\
from django.core.paginator import Page, Paginator
from django.utils.translation import gettext_lazy as _
from typing_extensions import assert_type

paginator = Paginator([1, 2, 3], 2, error_messages={"no_results": _("Nothing here")})
for page in paginator:
    assert_type(page, Page)
"""
    )
    assert [r for r in results if r.type == "error"] == []
