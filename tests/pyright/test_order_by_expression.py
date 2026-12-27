from .base import run_pyright


def test_order_by_expression() -> None:
    results = run_pyright(
        """\
from django.db.models import Expression, F, OrderBy
from django.db.models.functions import Lower
from typing_extensions import assert_type

ordering = F("name").desc()
assert_type(ordering.expression, Expression | F)
if isinstance(ordering.expression, F):
    assert_type(ordering.expression, F)
    assert_type(ordering.expression.name, str)
else:
    assert_type(ordering.expression, Expression)

ordering.expression = F("title")
ordering.expression = Lower("title")
OrderBy(Lower("name")).expression.copy()
"""
    )
    assert [r for r in results if r.type == "error"] == []
