from collections.abc import Sequence

from django.db.models.constraints import BaseConstraint, Deferrable
from django.db.models.expressions import Combinable
from django.db.models.query_utils import Q
from django.utils.functional import _StrOrPromise

class ExclusionConstraint(BaseConstraint):
    expressions: Sequence[tuple[str | Combinable, str]]
    index_type: str
    condition: Q | None
    deferrable: Deferrable | None
    include: tuple[str, ...]
    def __init__(
        self,
        *,
        name: str,
        expressions: Sequence[tuple[str | Combinable, str]],
        condition: Q | None = ...,
        index_type: str | None = ...,
        deferrable: Deferrable | None = None,
        include: list[str] | tuple[str, ...] | None = None,
        violation_error_code: str | None = None,
        violation_error_message: _StrOrPromise | None = None,
    ) -> None: ...
