from collections.abc import Sequence
from typing import Any, Literal, overload

from django.utils.functional import _StrOrPromise

from .backends.base import BaseEmailBackend
from .backends.console import EmailBackend as ConsoleEmailBackend
from .backends.dummy import EmailBackend as DummyEmailBackend
from .backends.filebased import EmailBackend as FileEmailBackend
from .backends.locmem import EmailBackend as LocmemEmailBackend
from .backends.smtp import EmailBackend as SmtpEmailBackend
from .message import DEFAULT_ATTACHMENT_MIME_TYPE as DEFAULT_ATTACHMENT_MIME_TYPE
from .message import BadHeaderError as BadHeaderError
from .message import EmailAlternative as EmailAlternative
from .message import EmailAttachment as EmailAttachment
from .message import EmailMessage as EmailMessage
from .message import EmailMultiAlternatives as EmailMultiAlternatives
from .message import SafeMIMEMultipart as SafeMIMEMultipart
from .message import SafeMIMEText as SafeMIMEText
from .message import forbid_multi_line_headers as forbid_multi_line_headers
from .utils import DNS_NAME as DNS_NAME
from .utils import CachedDnsName as CachedDnsName

@overload
def get_connection(
    backend: Literal["django.core.mail.backends.smtp.EmailBackend"], fail_silently: bool = ..., **kwds: Any
) -> SmtpEmailBackend: ...
@overload
def get_connection(
    backend: Literal["django.core.mail.backends.console.EmailBackend"], fail_silently: bool = ..., **kwds: Any
) -> ConsoleEmailBackend: ...
@overload
def get_connection(
    backend: Literal["django.core.mail.backends.filebased.EmailBackend"], fail_silently: bool = ..., **kwds: Any
) -> FileEmailBackend: ...
@overload
def get_connection(
    backend: Literal["django.core.mail.backends.locmem.EmailBackend"], fail_silently: bool = ..., **kwds: Any
) -> LocmemEmailBackend: ...
@overload
def get_connection(
    backend: Literal["django.core.mail.backends.dummy.EmailBackend"], fail_silently: bool = ..., **kwds: Any
) -> DummyEmailBackend: ...
@overload
def get_connection(backend: str | None = ..., fail_silently: bool = ..., **kwds: Any) -> BaseEmailBackend: ...
def send_mail(
    subject: _StrOrPromise,
    message: _StrOrPromise,
    from_email: str | None,
    recipient_list: list[str],
    fail_silently: bool = ...,
    auth_user: str | None = ...,
    auth_password: str | None = ...,
    connection: Any | None = ...,
    html_message: str | None = ...,
) -> int: ...
def send_mass_mail(
    datatuple: Sequence[tuple[str, str, str | None, Sequence[str]]],
    fail_silently: bool = ...,
    auth_user: str | None = ...,
    auth_password: str | None = ...,
    connection: Any | None = ...,
) -> int: ...
def mail_admins(
    subject: _StrOrPromise,
    message: _StrOrPromise,
    fail_silently: bool = ...,
    connection: Any | None = ...,
    html_message: str | None = ...,
) -> None: ...
def mail_managers(
    subject: _StrOrPromise,
    message: _StrOrPromise,
    fail_silently: bool = ...,
    connection: Any | None = ...,
    html_message: str | None = ...,
) -> None: ...

outbox: list[EmailMessage] = ...
