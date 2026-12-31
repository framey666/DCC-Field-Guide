"""Build the e-book (EPUB 3) from the same chapters as the website.

    npm run epub-pictures                      (draws the pictures first)
    python tools/epub/build-epub.py [output]   (default: site/files/dcc-field-guide.epub)
    python tools/epub/build-epub.py --book concise/book.yml [output]

The second form builds a separate edition. Its book.yml has its own title, nav
and chapter folder; anything it leaves out comes from mkdocs.yml. Its links to
the full book go to the website, and are checked against chapters/.

Chapter order and Part names come from the nav in mkdocs.yml, and the quote
boxes and titles use the website's own hooks, so there is nothing to keep in
step by hand. What differs from the website, for the sake of a small screen:

- tables with four or more columns are set as one entry per row;
- wide diagrams are drawn tall (see render-pictures.mjs);
- links between chapters stay inside the book.

The build stops on a link, picture or Part it can't resolve. It needs only
what the website build already installs (Python-Markdown and PyYAML).
"""

import argparse
import os
import re
import subprocess
import sys
import uuid
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone
from html import escape, unescape
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "hooks"))
import artwork  # noqa: E402
import callouts  # noqa: E402
import chapter_titles  # noqa: E402
import static_diagrams  # noqa: E402

DOCS = ROOT / "chapters"
PICTURES = ROOT / "build" / "epub-pictures"
HERE = Path(__file__).resolve().parent
# About the downloads themselves, so there's no point carrying it in one.
LEFT_OUT = {"get-the-files.md"}
WIDE_TABLE = 4  # columns
XHTML = "http://www.w3.org/1999/xhtml"

problems = []


def convert(name):
    """One chapter's Markdown as an XHTML element tree."""
    text = (DOCS / name).read_text(encoding="utf-8").replace("\r\n", "\n")

    def picture(found):
        source = found.group(1)
        alt = static_diagrams.alt_text(source) or "Diagram"
        return "![%s](%s.png){ .diagram }" % (alt, static_diagrams.fingerprint(source))

    text = static_diagrams.FENCE.sub(picture, text)
    html = markdown.markdown(
        text,
        extensions=["admonition", "attr_list", "md_in_html", "tables", "toc", "pymdownx.superfences"],
        output_format="xhtml",
    )
    html = callouts.on_page_content(html, None, None, None)
    html = re.sub(r"<!--.*?-->", "", html, flags=re.DOTALL)
    # XML knows only five named entities; turn any others into characters.
    html = re.sub(
        r"&(?!(?:amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)(\w+);",
        lambda m: unescape(m.group(0)),
        html,
    )
    return ET.fromstring("<section>" + html + "</section>")


def words(el):
    return " ".join("".join(el.itertext()).split())


def set_title(body):
    """Split "Chapter N: Title, or subtitle" like the website. Returns the short title."""
    h1 = body.find("h1")
    full = words(h1)
    label, title, subtitle = chapter_titles.split_title(full)
    if len(h1) == 0 and (label or subtitle):
        h1.text = None
        if label:
            span = ET.SubElement(h1, "span", {"class": "label"})
            span.text, span.tail = label, " " + title
        else:
            h1.text = title
        if subtitle:
            ET.SubElement(h1, "span", {"class": "sub"}).text = "or " + subtitle
    return "%s: %s" % (label, title) if label else title


def move(source, target):
    """Copy an element's text and children into another."""
    if len(target):
        target[-1].tail = (target[-1].tail or "") + (source.text or "")
    else:
        target.text = (target.text or "") + (source.text or "")
    target.extend(list(source))


def unroll_wide_tables(body):
    for parent in list(body.iter()):
        for at, table in enumerate(list(parent)):
            if table.tag != "table":
                continue
            heads = [words(th) for th in table.iter("th")]
            if len(heads) < WIDE_TABLE:
                continue
            entries = ET.Element("div", {"class": "entries"})
            entries.tail = table.tail
            for row in table.find("tbody"):
                entry = ET.SubElement(entries, "div", {"class": "entry"})
                for n, (head, cell) in enumerate(zip(heads, row)):
                    if n and not words(cell):
                        continue
                    p = ET.SubElement(entry, "p", {"class": "field" if n else "name"})
                    if n and head:
                        label = ET.SubElement(p, "span", {"class": "fieldname"})
                        label.text, label.tail = head + ":", " "
                    move(cell, p)
            parent[at] = entries


def set_pictures(body, name, used):
    parents = {child: parent for parent in body.iter() for child in parent}
    for img in list(body.iter("img")):
        src = img.get("src")
        drawing = "assets/art/" in src
        file = Path(src).stem + ".png"
        holder = parents[img]
        if name == "index.md" and Path(src).stem == "cover":
            parents[holder].remove(holder)  # it's already on the cover
            continue
        if holder.tag != "p" or len(holder) != 1 or words(holder):
            problems.append("%s: picture %s is not on its own line" % (name, src))
        if not (PICTURES / file).is_file():
            problems.append("%s: no picture %s. Run 'npm run epub-pictures'" % (name, file))
        used.add(file)
        holder.tag = "div"
        holder.set("class", "picture drawing" if drawing else "picture")
        tail = img.tail
        alt = img.get("alt", "")
        img.attrib.clear()
        img.attrib.update({"src": "images/" + file, "alt": alt})
        img.tail = tail


def check_site_link(href, name, site_url):
    """A link to a page of the website must match a chapter file."""
    page = href[len(site_url):].partition("#")[0].strip("/")
    if page and not (ROOT / "chapters" / (page + ".md")).is_file():
        problems.append("%s: no chapter behind website link %s" % (name, href))


def set_links(body, name, in_book, site_url):
    parents = {child: parent for parent in body.iter() for child in parent}
    # Drop the home page's pointer to the downloads.
    for a in list(body.iter("a")):
        if a.get("href", "").split("#")[0] in LEFT_OUT:
            el = a
            while el is not body and el.tag != "li":
                el = parents[el]
            if el is body:
                problems.append("%s: link to a page the e-book leaves out" % name)
            else:
                parents[el].remove(el)
    for a in body.iter("a"):
        href = a.get("href")
        if href is None or re.match(r"[a-z]+:", href):
            if href and href.startswith(site_url):
                check_site_link(href, name, site_url)
            continue
        page, _, anchor = href.partition("#")
        page = page or name
        if page not in in_book:
            problems.append("%s: link to %s, which is not in the book" % (name, href))
            continue
        a.set("href", page[:-3] + ".xhtml" + ("#" + anchor if anchor else ""))


def page_xml(title, inner, kind):
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
        '<html xmlns="%s" xmlns:epub="http://www.idpf.org/2007/ops" lang="en-GB" xml:lang="en-GB">\n'
        '<head><meta charset="utf-8"/><title>%s</title>'
        '<link rel="stylesheet" type="text/css" href="epub.css"/></head>\n'
        '<body><section epub:type="%s"%s>\n%s\n</section></body>\n</html>\n'
    ) % (XHTML, escape(title), kind, ' class="part"' if kind == "part" else "", inner)


def inner_xml(el):
    # Some readers trip over <td/>, so only the true void elements are self-closed.
    xml = "".join(ET.tostring(child, encoding="unicode", short_empty_elements=False) for child in el)
    return escape(el.text or "", quote=False) + re.sub(r"></(?:br|hr|img)>", "/>", xml)


def commit():
    try:
        return subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, check=True, capture_output=True, text=True
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def notice(config, now):
    version = commit()
    url = escape(config["site_url"])
    return """<h1>{title}</h1>
<p>{author}</p>
<p><b>Unofficial. Not MOD or IASME endorsed.</b> All examples are notional.</p>
<p>This book is not produced, endorsed, approved or checked by the Ministry of Defence, IASME or any certification body. Where it disagrees with current official guidance, follow the official guidance.</p>
<p>In this edition, wide tables are set as entries, one per row. Where the text mentions a column, look for the label in italics.</p>
<p>Built on {date}{version}. This copy won't update itself. The website is the current version: <a href="{url}">{url}</a></p>
<p>Text: CC BY 4.0. Code: MIT.</p>""".format(
        title=escape(config["site_name"]),
        author=escape(config["site_author"]),
        date="%d %s" % (now.day, now.strftime("%B %Y")),
        version=" from version " + version if version else "",
        url=url,
    )


def main():
    global DOCS
    options = argparse.ArgumentParser()
    options.add_argument("--book", help="settings for a separate edition, such as concise/book.yml")
    options.add_argument("output", nargs="?")
    options = options.parse_args()
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    if options.book:
        config.update(yaml.safe_load((ROOT / options.book).read_text(encoding="utf-8")))
        DOCS = ROOT / config["docs_dir"]
    out = ROOT / "site" / "files" / config.get("file_name", "dcc-field-guide.epub")
    if options.output:
        out = Path(options.output)
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    now = datetime.fromtimestamp(int(epoch), timezone.utc) if epoch else datetime.now(timezone.utc)

    # nav entries are {title: file} or {Part name: [entries]}.
    sections = []
    for item in config["nav"]:
        (title, target), = item.items()
        if isinstance(target, list):
            sections.append((title, [f for entry in target for f in entry.values()]))
        else:
            sections.append((None, [target]))
    sections = [(t, [f for f in fs if f not in LEFT_OUT]) for t, fs in sections]
    sections = [(t, fs) for t, fs in sections if fs]
    in_book = {f for _, fs in sections for f in fs}

    pages = [("notice", "About this copy", page_xml("About this copy", notice(config, now), "frontmatter"))]
    toc = [("notice.xhtml", "About this copy", [])]
    ids, links, used = {}, [], set()

    for section, files in sections:
        entries = []
        for name in files:
            body = convert(name)
            title = set_title(body)
            if name == "index.md":
                title = "Start here"
            unroll_wide_tables(body)
            set_pictures(body, name, used)
            set_links(body, name, in_book, config["site_url"])
            for el in body.iter():
                for attribute in ("markdown", "loading", "align", "style"):
                    el.attrib.pop(attribute, None)
            slug = name[:-3]
            ids[slug + ".xhtml"] = {el.get("id") for el in body.iter() if el.get("id")}
            links += [(name, a.get("href")) for a in body.iter("a") if ".xhtml" in a.get("href", "")]
            entries.append((slug, title, page_xml(title, inner_xml(body), "chapter")))
        if section is None:
            pages += entries
            toc += [(slug + ".xhtml", title, []) for slug, title, _ in entries]
            continue
        opener = artwork.PART_OPENERS.get(files[0])
        children = [(slug + ".xhtml", title) for slug, title, _ in entries]
        if opener:
            number, _, art, alt = opener
            picture = Path(art).stem + ".png"
            used.add(picture)
            label, _, rest = section.partition(": ")
            inner = (
                '<h1><span class="label">%s</span> %s</h1>'
                '<div class="picture drawing"><img src="images/%s" alt="%s"/></div>'
            ) % (escape(label), escape(rest), picture, escape(alt))
            pages.append(("part-%d" % number, section, page_xml(section, inner, "part")))
            toc.append(("part-%d.xhtml" % number, section, children))
        else:
            if section.startswith("Part "):
                problems.append("%s has no opener in hooks/artwork.py" % section)
            toc.append((children[0][0], section, children))
        pages += entries

    for name, href in links:
        page, _, anchor = href.partition("#")
        if anchor and anchor not in ids[page]:
            problems.append("%s: no heading for link %s" % (name, href))
    if problems:
        sys.exit("E-book not built:\n  " + "\n  ".join(problems))

    def entry(href, title, children):
        inside = "<ol>%s</ol>" % "".join(entry(h, t, []) for h, t in children) if children else ""
        return '<li><a href="%s">%s</a>%s</li>' % (href, escape(title), inside)

    contents = '<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>%s</ol></nav>' % "".join(
        entry(*item) for item in toc
    )
    pages.insert(1, ("nav", "Contents", page_xml("Contents", contents, "frontmatter")))

    # The older contents format, for readers that still want it.
    # Each edition needs its own, or an e-reader treats one as an update of the other.
    edition = config["site_url"] + ("#" + config["docs_dir"] if options.book else "")
    uid = "urn:uuid:%s" % uuid.uuid5(uuid.NAMESPACE_URL, edition)
    count = iter(range(1, 10000))

    def point(href, title, children):
        n = next(count)
        return '<navPoint id="n%d" playOrder="%d"><navLabel><text>%s</text></navLabel><content src="%s"/>%s</navPoint>' % (
            n, n, escape(title), href, "".join(point(h, t, []) for h, t in children),
        )

    # Two entries for one page must share a playOrder, so the appendix heading is
    # listed through its pages alone.
    points = "".join(
        point(*item) if not item[2] or item[0] != item[2][0][0] else "".join(point(h, t, []) for h, t in item[2])
        for item in toc
    )
    ncx = (
        '<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
        '<head><meta name="dtb:uid" content="%s"/></head><docTitle><text>%s</text></docTitle><navMap>%s</navMap></ncx>'
    ) % (uid, escape(config["site_name"]), points)

    items = "".join(
        '<item id="p-%s" href="%s.xhtml" media-type="application/xhtml+xml"%s/>\n'
        % (slug, slug, ' properties="nav"' if slug == "nav" else "")
        for slug, _, _ in pages
    ) + "".join('<item id="i-%s" href="images/%s" media-type="image/png"/>\n' % (f[:-4], f) for f in sorted(used))
    opf = """<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en-GB">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier>
<dc:title>{title}</dc:title>
<dc:creator>{author}</dc:creator>
<dc:language>en-GB</dc:language>
<dc:description>{description}</dc:description>
<dc:rights>{rights}</dc:rights>
<meta property="dcterms:modified">{modified}</meta>
<meta property="schema:accessMode">textual</meta>
<meta property="schema:accessMode">visual</meta>
<meta property="schema:accessModeSufficient">textual</meta>
<meta property="schema:accessibilityFeature">alternativeText</meta>
<meta property="schema:accessibilityFeature">tableOfContents</meta>
<meta property="schema:accessibilityHazard">none</meta>
<meta name="cover" content="cover"/>
</metadata>
<manifest>
<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
<item id="css" href="epub.css" media-type="text/css"/>
<item id="cover" href="images/cover.jpg" media-type="image/jpeg" properties="cover-image"/>
{items}</manifest>
<spine toc="ncx">
{spine}</spine>
</package>
""".format(
        uid=uid,
        title=escape(config["site_name"]),
        author=escape(config["site_author"]),
        description=escape(config["site_description"]),
        rights=escape(config["copyright"]),
        modified=now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        items=items,
        spine="".join('<itemref idref="p-%s"/>\n' % slug for slug, _, _ in pages),
    )

    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as book:
        # Must come first and uncompressed: it's how readers recognise an EPUB.
        book.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
        book.writestr(
            "META-INF/container.xml",
            '<?xml version="1.0"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
            '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>',
        )
        book.writestr("OEBPS/content.opf", opf)
        book.writestr("OEBPS/toc.ncx", ncx)
        book.write(HERE / "epub.css", "OEBPS/epub.css")
        book.write(HERE / config.get("cover", "cover.jpg"), "OEBPS/images/cover.jpg")
        for file in sorted(used):
            book.write(PICTURES / file, "OEBPS/images/" + file)
        for slug, _, xml in pages:
            book.writestr("OEBPS/%s.xhtml" % slug, xml)
    print("%s: %d pages, %.1f MB" % (out, len(pages), out.stat().st_size / 1e6))


if __name__ == "__main__":
    main()
