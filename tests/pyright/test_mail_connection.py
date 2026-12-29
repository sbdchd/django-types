from .base import run_pyright


def test_get_connection_returns_the_named_backend() -> None:
    results = run_pyright(
        """\
from typing import Any

from django.core.mail import get_connection
from django.core.mail.backends.base import BaseEmailBackend
from django.core.mail.backends.console import EmailBackend as ConsoleBackend
from django.core.mail.backends.dummy import EmailBackend as DummyBackend
from django.core.mail.backends.filebased import EmailBackend as FileBackend
from django.core.mail.backends.locmem import EmailBackend as LocmemBackend
from django.core.mail.backends.smtp import EmailBackend as SmtpBackend
from typing_extensions import assert_type

def connect(path: str, optional_path: str | None, options: dict[str, Any]) -> None:
    assert_type(get_connection(), BaseEmailBackend)
    assert_type(get_connection(None, True), BaseEmailBackend)
    assert_type(get_connection(path), BaseEmailBackend)
    assert_type(get_connection(backend=optional_path, **options), BaseEmailBackend)
    assert_type(get_connection("example.mail.CustomBackend"), BaseEmailBackend)

    smtp = get_connection("django.core.mail.backends.smtp.EmailBackend", host="localhost", port=25)
    assert_type(smtp, SmtpBackend)
    smtp.ssl_context.check_hostname = False
    smtp.connection_class(smtp.host, smtp.port)

    console = get_connection(backend="django.core.mail.backends.console.EmailBackend", fail_silently=True)
    assert_type(console, ConsoleBackend)
    console.stream.flush()

    file = get_connection("django.core.mail.backends.filebased.EmailBackend", file_path="mails")
    assert_type(file, FileBackend)
    assert_type(file.file_path, str)

    assert_type(get_connection("django.core.mail.backends.dummy.EmailBackend"), DummyBackend)
    assert_type(get_connection("django.core.mail.backends.locmem.EmailBackend"), LocmemBackend)

    with get_connection() as connection:
        assert_type(connection, BaseEmailBackend)
"""
    )
    assert [r for r in results if r.type == "error"] == []
