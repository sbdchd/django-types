from .base import run_pyright


def test_trigram_word_functions_take_the_string_first() -> None:
    """The word variants (Django 4.2) take the string before the expression, unlike TrigramSimilarity."""
    results = run_pyright(
        """\
from django.contrib.postgres.search import (
    TrigramStrictWordDistance,
    TrigramStrictWordSimilarity,
    TrigramWordDistance,
    TrigramWordSimilarity,
)
from django.db.models import F

TrigramWordSimilarity("lebron", "search_text")
TrigramStrictWordSimilarity("lebron", F("search_text"))
TrigramWordDistance("lebron", "search_text")
TrigramStrictWordDistance(F("query"), "search_text")
"""
    )
    assert [r for r in results if r.type == "error"] == []
