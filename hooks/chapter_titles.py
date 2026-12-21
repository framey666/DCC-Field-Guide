"""Set chapter titles like a book's: label, title, subtitle.

Every chapter heading follows the house pattern

    # Chapter 10: The last mile to Level 3, or the wall, the cliff edge and the bill

This hook wraps the three parts of the page's top heading in spans, so the
stylesheet can show "Chapter 10" as a small label, the title large, and the
"or ..." subtitle in italic underneath. The words, their order and the
punctuation are unchanged, and the separators are kept as visually hidden
text, so screen readers, search and copy-paste still get the full title.
Headings that don't fit the pattern are left alone. Standard library only.
"""

import re

H1 = re.compile(r'(<h1(?: [^>]*)?>)(.*?)(<a class="headerlink"[^>]*>.*?</a>)?(</h1>)', re.DOTALL)
LABEL = re.compile(r"^((?:Chapter \d+)|(?:Worked example [A-Z])|Appendix)\s*:\s*(.+)$", re.DOTALL)
SUBTITLE = ", or "


def split_title(text):
    """Return (label, title, subtitle); label and subtitle may be None."""
    label = None
    found = LABEL.match(text)
    if found:
        label, text = found.group(1), found.group(2)
    subtitle = None
    cut = text.rfind(SUBTITLE)
    if cut > 0:
        text, subtitle = text[:cut], text[cut + len(SUBTITLE):]
    return label, text, subtitle


def on_page_content(html, page, config, files):
    found = H1.search(html)
    if not found:
        return html
    opening, text, anchor, closing = found.groups()
    # Only plain-text headings: leave anything with markup in it alone.
    if "<" in text:
        return html
    label, title, subtitle = split_title(text.strip())
    if label is None and subtitle is None:
        return html
    parts = []
    if label:
        parts.append('<span class="dcc-title-label">%s</span>' % label)
        parts.append('<span class="dcc-sr">: </span>')
    parts.append('<span class="dcc-title-main">%s</span>' % title)
    if subtitle:
        parts.append(
            '<span class="dcc-title-sub"><span class="dcc-sr">, </span>or %s</span>'
            % subtitle
        )
    opening = opening.replace("<h1", '<h1 class="dcc-title"', 1) if "class=" not in opening else opening
    new = opening + "".join(parts) + (anchor or "") + closing
    return html[: found.start()] + new + html[found.end():]
