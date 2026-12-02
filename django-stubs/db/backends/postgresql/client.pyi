from typing import ClassVar

from django.db.backends.base.client import BaseDatabaseClient

class DatabaseClient(BaseDatabaseClient):
    executable_name: ClassVar[str]
    @classmethod
    def runshell_db(cls, conn_params: dict[str, str]) -> None: ...
    def runshell(self, parameters: list[str]) -> None: ...
