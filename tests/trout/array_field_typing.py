from __future__ import annotations

from django.contrib.postgres.fields import ArrayField
from django.db import models
from typing_extensions import assert_type


class ArrayModel(models.Model):
    strings = ArrayField(models.CharField(max_length=10), default=list)
    nullable = ArrayField(models.IntegerField(), null=True)
    nullable_items = ArrayField(models.IntegerField(null=True))
    nested = ArrayField(ArrayField(models.IntegerField()))
    annotated: ArrayField[list[str]] = ArrayField(models.CharField(max_length=10))
    explicit = ArrayField[list[str]](models.CharField(max_length=10))


def check_array_field_types(obj: ArrayModel) -> None:
    assert_type(obj.strings, list[str])
    assert_type(obj.nullable, list[int] | None)
    assert_type(obj.nullable_items, list[int | None])
    assert_type(obj.annotated, list[str])
    assert_type(obj.explicit, list[str])

    # mypy infers `Any` for the items of a nested array, so don't use assert_type
    nested_item: int = obj.nested[0][0]
    print(nested_item)

    obj.strings = ["a", "b"]
    obj.nullable = None
    obj.nested = [[1, 2], [3]]
