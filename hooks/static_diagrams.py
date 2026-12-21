"""Swap each ```mermaid block for its pre-drawn SVG picture.

The pictures are drawn at build time by tools/render-diagrams.mjs (run
"npm run diagrams" first). This keeps the website free of outside scripts,
so it works on locked-down networks, and the diagrams print properly.

The Markdown sources stay as Mermaid text, so they are still easy to edit.
Plain standard-library Python: no network, nothing run, nothing installed.
"""

import hashlib
import logging
import os
import posixpath
import re

log = logging.getLogger("mkdocs.hooks.static_diagrams")

DIAGRAM_DIR = "assets/diagrams"  # relative to chapters/ (the docs_dir)

# Same rule as the drawing script: a fence line of ```mermaid, the diagram, then ```.
FENCE = re.compile(r"^```mermaid[ \t]*\n(.*?)\n```[ \t]*$", re.MULTILINE | re.DOTALL)


# Bump when the drawing colours change. Must match render-diagrams.mjs.
DRAWING_STYLE = "style-2"


def fingerprint(source):
    """Short SHA-256 of the diagram text. Must match render-diagrams.mjs."""
    text = source.replace("\r\n", "\n").strip()
    salted = DRAWING_STYLE + "\n" + text
    return hashlib.sha256(salted.encode("utf-8")).hexdigest()[:16]


# Each diagram carries its own description, written in the Mermaid text as
#     accDescr: One or two sentences saying what the picture shows.
# It becomes the picture's alt text, so screen reader users get the same
# content. Mermaid also puts it inside the SVG. A diagram without one fails
# the strict build.
DESCRIPTION = re.compile(r"^[ \t]*accDescr[ \t]*:[ \t]*(.+?)[ \t]*$", re.MULTILINE)


def alt_text(source):
    """The diagram's accDescr line, made safe for Markdown image alt text."""
    found = DESCRIPTION.search(source)
    if not found:
        return None
    text = found.group(1)
    for ch in "\\[]":
        text = text.replace(ch, "\\" + ch)
    return text


def on_page_markdown(markdown, page, config, files):
    page_dir = posixpath.dirname(page.file.src_uri)
    missing = []
    undescribed = []

    def swap(match):
        name = fingerprint(match.group(1)) + ".svg"
        on_disk = os.path.join(config["docs_dir"], DIAGRAM_DIR, name)
        if not os.path.isfile(on_disk):
            missing.append(name)
        link = posixpath.relpath(posixpath.join(DIAGRAM_DIR, name), page_dir or ".")
        alt = alt_text(match.group(1))
        if alt is None:
            undescribed.append(name)
            alt = "Diagram"
        return "![" + alt + "](" + link + "){ .dcc-diagram loading=lazy }"

    markdown = FENCE.sub(swap, markdown.replace("\r\n", "\n"))
    for name in missing:
        log.error(
            "%s: no picture for a diagram (%s). Run 'npm run diagrams' and build again.",
            page.file.src_uri,
            name,
        )
    for name in undescribed:
        log.error(
            "%s: a diagram (%s) has no 'accDescr:' line. Add one sentence or "
            "two saying what it shows; it becomes the alt text.",
            page.file.src_uri,
            name,
        )
    return markdown
