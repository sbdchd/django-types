from .base import run_pyright


def test_prefetch_to_attr_is_readable() -> None:
    """Django stores the to_attr argument on the Prefetch, and helpers hand a Prefetch around and read it back."""
    results = run_pyright(
        """\
from django.contrib.auth.models import User
from django.db.models import Prefetch

def owners(to_attr: str) -> Prefetch[User]:
    return Prefetch("groups", to_attr=to_attr)

prefetch = owners("owner_rows")
reveal_type(prefetch.to_attr)
Prefetch("groups", queryset=User.objects.all(), to_attr=prefetch.to_attr)
"""
    )
    assert [r for r in results if r.type == "error"] == []
    assert [r.message for r in results if r.type == "information"] == ['Type of "prefetch.to_attr" is "str | None"']
