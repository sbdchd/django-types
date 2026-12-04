from .base import run_pyright


def test_lookup_expression() -> None:
    results = run_pyright(
        """\
from django.db.models import Expression, F
from django.db.models.lookups import GreaterThan

def accept(expression: Expression) -> None: ...
accept(GreaterThan(F("count"), 0))
"""
    )
    assert [r for r in results if r.type == "error"] == []
