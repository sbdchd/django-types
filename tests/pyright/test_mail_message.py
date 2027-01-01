from .base import run_pyright


def test_alternatives_are_named_tuples() -> None:
    """A test reads the HTML part of a message, as the Django docs show it."""
    results = run_pyright(
        """\
from django.core.mail import EmailAlternative, EmailMultiAlternatives
from typing_extensions import assert_type

msg = EmailMultiAlternatives("Hello", "Text", alternatives=[("<p>Text</p>", "text/html")])
msg.attach_alternative("<b>Text</b>", "text/html")
assert_type(msg.alternatives, list[EmailAlternative])
assert_type(msg.alternatives[0].mimetype, str)
assert msg.alternatives[0].content == "<p>Text</p>"
assert_type(msg.body_contains("Text"), bool)

for content, mimetype in msg.alternatives:
    assert_type(mimetype, str)

EmailMultiAlternatives(alternatives=[EmailAlternative("<p>Text</p>", "text/html")])
EmailMultiAlternatives(alternatives=msg.alternatives)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_attachments_take_named_tuples() -> None:
    results = run_pyright(
        """\
from django.core.mail import EmailAttachment, EmailMessage, EmailMultiAlternatives

report = EmailAttachment("report.csv", b"a,b", "text/csv")
guessed = EmailAttachment(filename="report.csv", content="a,b", mimetype=None)
unnamed = EmailAttachment(None, "a,b", "text/csv")

EmailMessage(attachments=[report, guessed, unnamed])
EmailMultiAlternatives(attachments=[report, ("notes.txt", "Text"), ("notes.txt", "Text", "text/plain")])
EmailMessage(attachments=[("notes.txt",)])
"""
    )
    errors = [r for r in results if r.type == "error"]
    assert [r.line for r in errors] == [9]
