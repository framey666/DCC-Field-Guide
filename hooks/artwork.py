"""Put the book's line drawings into the page, so they follow light and dark mode.

The drawings live in chapters/assets/art/ as SVG files. Their colours are CSS
custom properties (--dcc-art-ink, --dcc-art-accent, --dcc-art-wash,
--dcc-art-paper) with the light-mode colours as fallbacks, so each file also
looks right on its own, on GitHub or in an <img>.

An <img> can't see the page's CSS, so this hook does two things:

1. Any Markdown image that points at assets/art/*.svg, such as the cover on
   the home page, is replaced by the drawing itself, inline. Its alt text
   becomes the drawing's accessible name.
2. The first chapter of each Part gets a small Part opener above its title:
   the Part's drawing and its name. The chapter files are not touched.

Standard library only; no network.
"""

import html as htmllib
import os
import re

ART_DIR = os.path.join(os.path.dirname(__file__), "..", "chapters", "assets", "art")

# First chapter of each Part -> (Part number, Part name, drawing, alt text).
PART_OPENERS = {
    "01-why-dcc-exists.md": (
        1, "Theory", "part-1.svg",
        "Line drawing of an open book with a compass lying on it.",
    ),
    "07-scoping.md": (
        2, "Practice", "part-2.svg",
        "Line drawing of a clipboard checklist, two items ticked, and a magnifying glass.",
    ),
    "13-the-hierarchy-of-requirements.md": (
        3, "For bid managers", "part-3.svg",
        "Line drawing of a balance: a stack of papers outweighs a pile of coins.",
    ),
    "18-two-strands.md": (
        4, "Frameworks (author's view)", "part-4.svg",
        "Line drawing of one solid sheet stacked over two dashed sheets, lined up beneath it.",
    ),
    "23-example-a-the-lost-bid.md": (
        5, "Worked examples", "part-5.svg",
        "Line drawing of a small factory with a sawtooth roof among hills, with a sheep.",
    ),
}

IMG = re.compile(r"<img\b[^>]*?\bsrc=\"(?:[^\"]*/)?assets/art/([\w-]+\.svg)\"[^>]*>")
ALT = re.compile(r"\balt=\"([^\"]*)\"")
CLASS = re.compile(r"\bclass=\"([^\"]*)\"")
H1 = re.compile(r"<h1\b")
BANNER = re.compile(r"<blockquote class=\"dcc-banner\">.*?</blockquote>", re.DOTALL)
COMMENT = re.compile(r"\s*<!--.*?-->", re.DOTALL)

_cache = {}


def inline_svg(name, alt):
    """Return the drawing as inline SVG, named by its alt text."""
    if name not in _cache:
        with open(os.path.join(ART_DIR, name), encoding="utf-8") as f:
            _cache[name] = COMMENT.sub("", f.read()).strip()
    label = htmllib.escape(alt, quote=True)
    return _cache[name].replace(
        "<svg ", '<svg role="img" aria-label="%s" focusable="false" ' % label, 1
    )


def _swap_img(found):
    tag = found.group(0)
    alt = ALT.search(tag)
    alt = htmllib.unescape(alt.group(1)) if alt else ""
    cls = CLASS.search(tag)
    cls = (cls.group(1) + " ") if cls else ""
    return '<span class="%sdcc-art">%s</span>' % (cls, inline_svg(found.group(1), alt))


def on_page_content(html, page, config, files):
    html = IMG.sub(_swap_img, html)
    opener = PART_OPENERS.get(os.path.basename(page.file.src_uri))
    if opener:
        number, name, art, alt = opener
        block = (
            '<div class="dcc-part-opener">'
            '<span class="dcc-art">%s</span>'
            '<p class="dcc-part-name"><span class="dcc-part-number">Part %d</span><span class="dcc-sr">: </span>%s</p>'
            "</div>"
        ) % (inline_svg(art, alt), number, htmllib.escape(name))
        # Straight after the unofficial banner, so the opener comes before
        # any other box (Part 4 opens with its author's-view box); else
        # just above the title.
        banner = BANNER.search(html)
        found = H1.search(html)
        at = banner.end() if banner else (found.start() if found else None)
        if at is not None:
            html = html[:at] + block + html[at:]
    return html
