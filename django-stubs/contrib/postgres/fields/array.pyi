from collections.abc import Callable, Iterable
from typing import Any, Generic, Literal, TypeVar, overload

from django.core.validators import _ValidatorCallable
from django.db.models import Choices
from django.db.models.expressions import Combinable
from django.db.models.fields import Field, _ChoicesFor, _ErrorMessagesMapping
from django.utils.functional import _StrOrPromise

from .mixins import CheckFieldDefaultMixin

_V = TypeVar("_V", bound=Any | None)
# `_V` is the type of the whole list, so `__new__` needs its own variable for the item type.
_ItemT = TypeVar("_ItemT")

class ArrayField(CheckFieldDefaultMixin, Field[_V | Combinable, _V], Generic[_V]):
    empty_strings_allowed: bool = ...
    size: int | None = ...
    default_validators: Any = ...
    from_db_value: Any = ...
    base_field: Field[_V, _V] = ...
    @overload
    def __new__(
        cls,
        base_field: Field[Any, _ItemT],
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
        default: list[_ItemT] | Callable[[], list[_ItemT]] = ...,
        editable: bool = ...,
        auto_created: bool = ...,
        serialize: bool = ...,
        unique_for_date: str | None = ...,
        unique_for_month: str | None = ...,
        unique_for_year: str | None = ...,
        choices: _ChoicesFor[list[_ItemT], Choices] = ...,
        help_text: _StrOrPromise = ...,
        db_column: str | None = ...,
        db_tablespace: str | None = ...,
        validators: Iterable[_ValidatorCallable] = ...,
        error_messages: _ErrorMessagesMapping | None = ...,
    ) -> ArrayField[list[_ItemT]]: ...
    @overload
    def __new__(
        cls,
        base_field: Field[Any, _ItemT],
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
        default: list[_ItemT] | Callable[[], list[_ItemT]] | None = ...,
        editable: bool = ...,
        auto_created: bool = ...,
        serialize: bool = ...,
        unique_for_date: str | None = ...,
        unique_for_month: str | None = ...,
        unique_for_year: str | None = ...,
        choices: _ChoicesFor[list[_ItemT], Choices] = ...,
        help_text: _StrOrPromise = ...,
        db_column: str | None = ...,
        db_tablespace: str | None = ...,
        validators: Iterable[_ValidatorCallable] = ...,
        error_messages: _ErrorMessagesMapping | None = ...,
    ) -> ArrayField[list[_ItemT] | None]: ...
    @property
    def description(self) -> str: ...  # type: ignore [override]
    def get_transform(self, name: Any) -> Any: ...
