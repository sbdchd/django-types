from .base import run_pyright


def test_field_file_committed_flag() -> None:
    """Django's own flag for a file that is not saved to storage yet, read by field validation and storage code."""
    results = run_pyright(
        """\
from django.db.models.fields.files import FieldFile

def unsaved(value: FieldFile) -> bool:
    return not value._committed
"""
    )
    assert [r for r in results if r.type == "error"] == []
