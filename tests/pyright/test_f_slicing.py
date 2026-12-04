from .base import run_pyright


def test_f_slicing() -> None:
    results = run_pyright(
        """\
from django.db.models import F
from django.db.models.expressions import Sliced
from typing_extensions import assert_type

assert_type(F("name")[1:5], Sliced)
assert_type(F("name")[0], Sliced)
"""
    )
    assert [r for r in results if r.type == "error"] == []
