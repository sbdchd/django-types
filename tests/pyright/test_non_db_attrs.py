from .base import run_pyright


def test_field_non_db_attrs() -> None:
    """Migration tooling reads the attributes Django ignores when it alters a column."""
    results = run_pyright(
        """\
from django.db import models

def ignored(field: models.Field[str, str]) -> tuple[str, ...]:
    return field.non_db_attrs
"""
    )
    assert [r for r in results if r.type == "error"] == []
