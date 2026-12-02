from typing import ClassVar

from django.db.backends.base.client import BaseDatabaseClient as BaseDatabaseClient

class DatabaseClient(BaseDatabaseClient):
    executable_name: ClassVar[str]
    wrapper_name: str = ...
