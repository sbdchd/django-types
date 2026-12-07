from collections.abc import Callable, Iterable
from typing import Any, Generic, Literal, TypeVar, overload

from django.core.validators import _ValidatorCallable
from django.db.models import Choices
from django.db.models.expressions import Combinable, Func
from django.db.models.fields import Field, _ChoicesFor, _ErrorMessagesMapping
from django.utils.functional import _StrOrPromise

from .mixins import CheckFieldDefaultMixin

_V = TypeVar("_V", bound=Any | None)

class ArrayField(CheckFieldDefaultMixin, Field[_V | Combinable, _V], Generic[_V]):
    empty_strings_allowed: bool = ...
    size: int | None = ...
    default_validators: Any = ...
    from_db_value: Any = ...
    base_field: Field[_V, _V] = ...
    @overload
    def __new__(
        cls,
        base_field: Field[Any, _V],
        size: int | None = ...,
        verbose_name: _StrOrPromise | None = ...,
        *,
        name: str | None = ...,
        primary_key: bool = ...,
        max_length: int | None = ...,
        unique: bool = ...,
        blank: bool = ...,
        null: Literal[False] = False,
        db_index: bool = ...,
        default: list[_V] | Callable[[], list[_V]] = ...,
        db_default: list[_V] | Func | None = ...,
        editable: bool = ...,
        auto_created: bool = ...,
        serialize: bool = ...,
        unique_for_date: str | None = ...,
        unique_for_month: str | None = ...,
        unique_for_year: str | None = ...,
        choices: _ChoicesFor[list[_V], Choices] = ...,
        help_text: _StrOrPromise = ...,
        db_column: str | None = ...,
        db_comment: str | None = ...,
        db_tablespace: str | None = ...,
        validators: Iterable[_ValidatorCallable] = ...,
        error_messages: _ErrorMessagesMapping | None = ...,
    ) -> ArrayField[list[_V]]: ...
    @overload
    def __new__(
        cls,
        base_field: Field[Any, _V],
        size: int | None = ...,
        verbose_name: _StrOrPromise | None = ...,
        *,
        name: str | None = ...,
        primary_key: bool = ...,
        max_length: int | None = ...,
        unique: bool = ...,
        blank: bool = ...,
        null: Literal[True],
        db_index: bool = ...,
        default: list[_V] | Callable[[], list[_V]] | None = ...,
        db_default: list[_V] | Func = ...,
        editable: bool = ...,
        auto_created: bool = ...,
        serialize: bool = ...,
        unique_for_date: str | None = ...,
        unique_for_month: str | None = ...,
        unique_for_year: str | None = ...,
        choices: _ChoicesFor[list[_V], Choices] = ...,
        help_text: _StrOrPromise = ...,
        db_column: str | None = ...,
        db_comment: str | None = ...,
        db_tablespace: str | None = ...,
        validators: Iterable[_ValidatorCallable] = ...,
        error_messages: _ErrorMessagesMapping | None = ...,
    ) -> ArrayField[list[_V] | None]: ...
    @property
    def description(self) -> str: ...  # type: ignore [override]
    def get_transform(self, name: Any) -> Any: ...
