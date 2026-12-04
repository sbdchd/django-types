from .base import run_pyright


def test_query_expression_inputs() -> None:
    results = run_pyright(
        """\
from django.db.models import Count, Model, Value

class Article(Model): ...
rows = Article.objects.all()
rows.annotate(total=Value(42))
Article.objects.aggregate(total=Count("pk"))
rows.annotate(total=42)
Article.objects.alias(total=42)
rows.aggregate(total=42)
async def check() -> None:
    await Article.objects.aaggregate(total=42)
"""
    )
    assert [r.line for r in results if r.type == "error"] == [7, 8, 9, 11]
