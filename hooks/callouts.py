"""Give the book's recurring quote boxes a class each, so they can be styled.

The chapters use plain Markdown blockquotes for several kinds of box, told
apart by their bold opening words:

    > **Unofficial. Not MOD or IASME endorsed.** ...   -> dcc-banner
    > **Notional example.** ...                         -> dcc-notional
    > **Part 4 is the author's view.** ...              -> dcc-view
    > **Myth: "..."** ...                               -> dcc-myth
    > **If you've come straight here.** ...             -> dcc-orient
    > **One bold line and nothing else.**               -> dcc-line (pull quote)

The Markdown stays as it is, so the files still read well on GitHub and in
any other renderer. This only adds a class to the HTML; anything it doesn't
recognise is left alone. Plain standard-library Python: no network.
"""

import re

OPENING = re.compile(
    r"<blockquote>(\s*<p><strong>(.*?)</strong>(.*?)</p>)", re.DOTALL
)

def classify(lead, rest, whole):
    lead_l = lead.lower()
    if lead_l.startswith("unofficial."):
        return "dcc-banner"
    if lead_l.startswith("notional example"):
        return "dcc-notional"
    if lead_l.startswith("myth"):
        return "dcc-myth"
    if "author's view" in lead_l or "author&#39;s view" in lead_l or "author’s view" in lead_l:
        return "dcc-view"
    if lead_l.startswith("if you've come straight here") or lead_l.startswith(
        "if you&#39;ve come straight here"
    ) or lead_l.startswith("if you’ve come straight here"):
        return "dcc-orient"
    if not rest.strip() and whole:
        return "dcc-line"
    return None


# Markdown merges two quote boxes that sit one after the other into one
# box. Split the "Unofficial" line back out, so whatever follows it (often an
# "author's view" note) gets its own box.
BANNER_THEN_MORE = re.compile(
    r"(<blockquote>\s*<p><strong>Unofficial\.(?:(?!</p>).)*</p>)(\s*)(?!</blockquote>)(?=<)",
    re.DOTALL,
)


def on_page_content(html, page, config, files):
    html = BANNER_THEN_MORE.sub(r"\1\n</blockquote>\n<blockquote>\2", html)
    out = []
    pos = 0
    for m in OPENING.finditer(html):
        # Is the bold paragraph the only thing in the box?
        after = html[m.end(1):]
        whole = after.lstrip().startswith("</blockquote>")
        cls = classify(m.group(2), m.group(3), whole)
        out.append(html[pos:m.start()])
        out.append('<blockquote class="%s">' % cls if cls else "<blockquote>")
        pos = m.start() + len("<blockquote>")
    out.append(html[pos:])
    return "".join(out)
