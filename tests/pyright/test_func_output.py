from .base import run_pyright


def test_func_output() -> None:
    results = run_pyright(
        """\
from django.db.models import Aggregate, Func, IntegerField, Max
from typing_extensions import assert_type

assert_type(Func("amount", output_field=IntegerField()), Func[IntegerField[int]])
assert_type(Aggregate("amount", output_field=IntegerField()).output_field, IntegerField[int])
assert_type(Max("amount", output_field=IntegerField()), Max[IntegerField[int]])
"""
    )
    assert [r for r in results if r.type == "error"] == []
