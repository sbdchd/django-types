from .base import run_pyright


def test_client_generic_returns_a_response() -> None:
    """Client.generic returns a response, like every other verb on Client."""
    results = run_pyright(
        """\
from django.test import Client

client = Client()
response = client.generic("PATCH", "/x/", data=b"{}", content_type="application/json")
reveal_type(response.status_code)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_url_patterns_is_heterogeneous() -> None:
    """A URL-introspection helper walks the resolver tree to enumerate routes."""
    results = run_pyright(
        """\
from django.urls import get_resolver
from django.urls.resolvers import URLResolver

for entry in get_resolver().url_patterns:
    if isinstance(entry, URLResolver):
        reveal_type(entry.namespace)
    else:
        reveal_type(entry.name)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_streaming_response_accepts_str_chunks() -> None:
    """A view streams rendered text - SSE, CSV, NDJSON - a chunk at a time."""
    results = run_pyright(
        """\
from django.http import StreamingHttpResponse

StreamingHttpResponse(iter(["a", "b"]))
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_session_payload_is_heterogeneous() -> None:
    """One decoded session holds several unrelated value types at once."""
    results = run_pyright(
        """\
from django.contrib.sessions.base_session import AbstractBaseSession

def read(session: AbstractBaseSession) -> tuple[str, int, list[dict[str, int]]]:
    data = session.get_decoded()
    user_id: str = data["_auth_user_id"]
    expiry: int = data["_session_expiry"]
    cart: list[dict[str, int]] = data["myapp_cart"]
    return user_id, expiry, cart
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_refresh_from_db_takes_any_iterable() -> None:
    """A caller refreshes a named subset of fields, passing a tuple."""
    results = run_pyright(
        """\
from django.db import models

class Foo(models.Model):
    pass

Foo().refresh_from_db(fields=("a", "b"))
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_non_interactive_questioner_verbosity_and_log() -> None:
    """A migration-graph check drives the autodetector and wants its reasons."""
    results = run_pyright(
        """\
from django.db.migrations.questioner import NonInteractiveMigrationQuestioner

def _eprint(message: str) -> None: ...

questioner = NonInteractiveMigrationQuestioner(
    specified_apps=set(), dry_run=True, verbosity=1, log=_eprint
)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_get_query_string_takes_values_to_encode() -> None:
    """ChangeList.get_query_string carries real values, not a dict[str, None]."""
    results = run_pyright(
        """\
from django.contrib.admin.views.main import ChangeList

def f(cl: ChangeList) -> str:
    return cl.get_query_string({"p": "2", "o": "-1"}, remove=["q"])
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_sql_flush_is_keyword_only_and_returns_statements() -> None:
    """sql_flush takes reset_sequences/allow_cascade by keyword and returns list[str]."""
    results = run_pyright(
        """\
from django.core.management.color import no_style
from django.db.backends.base.operations import BaseDatabaseOperations

def f(ops: BaseDatabaseOperations) -> list[str]:
    return ops.sql_flush(no_style(), ["app_thing"], reset_sequences=True, allow_cascade=False)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_migration_loader_takes_replace_migrations() -> None:
    """MigrationLoader accepts replace_migrations, as it has since Django 3.0."""
    results = run_pyright(
        """\
from django.db import connection
from django.db.migrations.loader import MigrationLoader

loader = MigrationLoader(connection, replace_migrations=False)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_client_query_params_is_a_mapping() -> None:
    """query_params is a mapping Django urlencodes, on every verb and on generic()."""
    results = run_pyright(
        """\
from django.test.client import AsyncClient, Client

def f(c: Client) -> int:
    return c.get("/", query_params={"q": "x", "page": 2}).status_code

async def g(c: AsyncClient) -> int:
    return (await c.generic("PATCH", "/", query_params={"q": "x"})).status_code
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_check_register_keeps_the_check_callable() -> None:
    """A registered system check is still called directly, e.g. from a test."""
    results = run_pyright(
        """\
from django.core.checks import CheckMessage, Error, Tags, register

@register(Tags.security)
def tagged(app_configs: object, **kwargs: object) -> list[CheckMessage]:
    return [Error("x")]

@register
def bare(app_configs: object, **kwargs: object) -> list[Error]:
    return []

reveal_type(tagged(None))
reveal_type(bare(None))
"""
    )
    assert [r for r in results if r.type == "error"] == []
    assert [r.message for r in results if r.type == "information"] == [
        'Type of "tagged(None)" is "list[CheckMessage]"',
        'Type of "bare(None)" is "list[Error]"',
    ]


def test_formset_factories_are_fully_typed() -> None:
    """The formset parameter is generic, so strict mode sees no Unknown in the factories."""
    results = run_pyright(
        """\
from django.forms.models import inlineformset_factory, modelformset_factory

reveal_type(inlineformset_factory)
reveal_type(modelformset_factory)
"""
    )
    assert [r for r in results if r.type == "error"] == []
    revealed = [r.message for r in results if r.type == "information"]
    assert len(revealed) == 2
    assert all("Unknown" not in message for message in revealed), revealed


def test_formset_errors() -> None:
    """Each entry is the form's ErrorDict, so errors can be read by field name."""
    results = run_pyright(
        """\
from typing import Any
from typing_extensions import assert_type
from django.forms import BaseFormSet
from django.forms.utils import ErrorDict, ErrorList

def check(formset: BaseFormSet[Any]) -> None:
    assert_type(formset.errors, list[ErrorDict])
    assert_type(formset.errors[0]["name"], ErrorList)
    for errors in formset.errors:
        for field, messages in errors.items():
            assert_type(field, str)
            assert_type(messages, ErrorList)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_get_language_without_active_translation() -> None:
    """There is no language after deactivate_all() or inside override(None)."""
    results = run_pyright(
        """\
from typing_extensions import assert_type
from django.utils.translation import get_language

assert_type(get_language(), str | None)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_subquery_output_field() -> None:
    results = run_pyright(
        """\
from typing import Any
from typing_extensions import assert_type
from django.db.models import Field, IntegerField, Model, QuerySet, Subquery

def ids(rows: QuerySet[Model]) -> Subquery[IntegerField[int]]:
    query = Subquery(rows, output_field=IntegerField())
    assert_type(query, Subquery[IntegerField[int]])
    assert_type(query.output_field, IntegerField[int])
    assert_type(Subquery(rows).output_field, Field[Any, Any])
    return query
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_create_superuser_optional_arguments() -> None:
    """Email and password are optional for superusers, like they are for users."""
    results = run_pyright(
        """\
from django.contrib.auth.models import User

async def create() -> None:
    User.objects.create_superuser("admin")
    User.objects.create_superuser("admin", password="secret")
    await User.objects.acreate_superuser("admin")
    await User.objects.acreate_superuser("admin", password="secret")
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_aauthenticate_without_a_request() -> None:
    """A backend can be asked without a request, authenticate() takes None as well."""
    results = run_pyright(
        """\
from django.contrib.auth import aauthenticate

async def check(username: str, password: str) -> bool:
    return await aauthenticate(None, username=username, password=password) is not None
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_email_attach_takes_any_mime_part() -> None:
    """EmailMessage.attach inserts every MIMEBase subclass, not only MIMEText."""
    results = run_pyright(
        """\
from email.mime.application import MIMEApplication
from email.mime.base import MIMEBase
from email.mime.image import MIMEImage
from email.mime.text import MIMEText
from django.core.mail import EmailMessage

def attach(message: EmailMessage, part: MIMEBase, data: bytes) -> None:
    message.attach(part)
    message.attach(MIMEApplication(data))
    message.attach(MIMEImage(data, "png"))
    message.attach(MIMEText("text"))
    message.attach("report.pdf", data, "application/pdf")
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_cookie_arguments() -> None:
    """A cookie set with SameSite=None has to be deleted with the same attribute."""
    results = run_pyright(
        """\
from datetime import timedelta

from django.conf import settings
from django.http import HttpResponse

samesite: str | None = settings.SESSION_COOKIE_SAMESITE or None

response = HttpResponse()
response.set_cookie("a", "b", max_age=timedelta(days=1), samesite=samesite)
response.delete_cookie("a", samesite=samesite)
response.delete_cookie("a", samesite="None")
"""
    )
    assert [r for r in results if r.type == "error"] == []
