from .base import run_pyright


def test_form_assertions_take_the_form() -> None:
    """Django 5.0 removed the assertFormError(response, "form", ...) signature."""
    results = run_pyright(
        """\
from django import forms
from django.test import SimpleTestCase

class NameForm(forms.Form):
    name = forms.CharField()

NameFormSet = forms.formset_factory(NameForm)

class NameTest(SimpleTestCase):
    def test_errors(self) -> None:
        form = NameForm({})
        self.assertFormError(form, "name", ["This field is required."])
        self.assertFormError(form, None, [], msg_prefix="form")

        formset = NameFormSet({})
        self.assertFormSetError(formset, 0, "name", "This field is required.")
        self.assertFormSetError(formset, None, None, [])
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_html_and_url_assertions_take_str() -> None:
    results = run_pyright(
        """\
from django.test import SimpleTestCase
from django.urls import reverse_lazy

class PageTest(SimpleTestCase):
    def test_page(self) -> None:
        html = self.client.get("/").content.decode()
        self.assertInHTML("<h1>Home</h1>", html)
        self.assertInHTML("<li>Item</li>", html, count=2)
        self.assertNotInHTML("<h1>Error</h1>", html, msg_prefix="home")
        self.assertURLEqual("/?a=1&b=2", reverse_lazy("home"))
"""
    )
    assert [r for r in results if r.type == "error"] == []
