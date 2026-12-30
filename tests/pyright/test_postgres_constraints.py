from __future__ import annotations

from .base import run_pyright


def test_exclusion_constraint_options() -> None:
    results = run_pyright(
        """\
from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import RangeOperators
from django.db.models import Deferrable
from django.utils.translation import gettext_lazy as _

constraint = ExclusionConstraint(
    name="exclude_overlapping_reservations",
    expressions=[
        ("timespan", RangeOperators.OVERLAPS),
        ("room", RangeOperators.EQUAL),
    ],
    deferrable=Deferrable.DEFERRED,
    include=["cancelled"],
    violation_error_code="overlap",
    violation_error_message=_("This room is already reserved."),
)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_btree_index_deduplicate_items() -> None:
    results = run_pyright(
        """\
from django.contrib.postgres.indexes import BTreeIndex

BTreeIndex(fields=["title"], name="title_idx", deduplicate_items=False)
"""
    )
    assert [r for r in results if r.type == "error"] == []
