from .base import run_pyright


def test_as_sql_params_can_hold_any_number_of_values() -> None:
    """A compiled expression has one parameter per placeholder, so as_sql returns a list or tuple of any length."""
    results = run_pyright(
        """\
from django.db.backends.base.base import BaseDatabaseWrapper
from django.db.models import Func
from django.db.models.sql.compiler import SQLCompiler

def compile_expression(
    expression: Func, compiler: SQLCompiler, connection: BaseDatabaseWrapper
) -> None:
    reveal_type(expression.as_sql(compiler, connection))
"""
    )
    assert [r.message for r in results] == [
        'Type of "expression.as_sql(compiler, connection)" is "tuple[str, list[Any] | tuple[Any, ...]]"'
    ]
