from .base import run_pyright


def test_database_wrapper_takes_one_database_settings() -> None:
    """A wrapper is built from one DATABASES entry, whose values are strings, ints, None and nested dicts."""
    results = run_pyright(
        """\
from django.db.backends.postgresql.base import DatabaseWrapper

wrapper = DatabaseWrapper({"NAME": "unused", "PORT": 5432, "OPTIONS": {"sslmode": "require"}, "TEST": None}, alias="replica")
"""
    )
    assert [r for r in results if r.type == "error"] == []
