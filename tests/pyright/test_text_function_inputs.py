from .base import run_pyright


def test_text_function_inputs() -> None:
    results = run_pyright(
        """\
from django.db.models import F, Value
from django.db.models.functions import Left, LPad, Repeat, Replace, Right, RPad, Substr

Left("name", F("size"))
Right("name", F("size") - 1)
Substr("name", F("start"), F("size"))
LPad("name", F("size"), F("fill"))
RPad("name", F("size"), F("fill"))
Repeat("name", F("size"))
Replace("name", F("old"), F("new"))
Replace("name", Value("old"))
"""
    )
    assert [r for r in results if r.type == "error"] == []
