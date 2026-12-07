from .base import run_pyright


def test_in_memory_storage_is_importable() -> None:
    """Test suites swap their file storage for InMemoryStorage, which Django has shipped since 4.2."""
    results = run_pyright(
        """\
from django.core.files.base import ContentFile
from django.core.files.storage import InMemoryStorage, Storage

storage: Storage = InMemoryStorage(location="/media", base_url="/media/")
name = storage.save("a.txt", ContentFile(b"x"))
reveal_type(name)
reveal_type(InMemoryStorage().base_url)
reveal_type(InMemoryStorage().location)
"""
    )
    assert [r for r in results if r.type == "error"] == []
    assert [r.message for r in results if r.type == "information"] == [
        'Type of "name" is "str"',
        'Type of "InMemoryStorage().base_url" is "str"',
        'Type of "InMemoryStorage().location" is "str"',
    ]
