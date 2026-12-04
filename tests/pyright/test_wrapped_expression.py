from .base import run_pyright


def test_wrapped_expression() -> None:
    results = run_pyright(
        """\
from django.db.models import ExpressionWrapper, F, IntegerField
from typing_extensions import assert_type

wrapped = ExpressionWrapper(F("count"), output_field=IntegerField())
assert_type(wrapped, ExpressionWrapper[F])
assert_type(wrapped.expression, F)
"""
    )
    assert [r for r in results if r.type == "error"] == []
