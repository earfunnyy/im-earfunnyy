from fasthtml.common import *


def CommandLine(command, output):
    return Div(
        Div(Span("visitor@portfolio:~$", cls="prompt"), Span(command)),
        Div(Span(output), style="margin-bottom: 15px; color: #c9d1d9"),
    )


def CopyableLink(text):
    js_code = f"navigator.clipboard.writeText('{text}'); alert('>> SYSTEM: Copied {text} to clipboard.'); return false;"

    return A(text, href="#", onclick=js_code, title="Click to copy", cls="copy-link")
