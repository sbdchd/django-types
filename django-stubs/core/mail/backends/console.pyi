from typing import Any

from django.core.mail.backends.base import BaseEmailBackend
from django.core.mail.message import EmailMessage

class EmailBackend(BaseEmailBackend):
    stream: Any
    def write_message(self, message: EmailMessage) -> None: ...
