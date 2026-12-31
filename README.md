# DCC-Field-Guide

## Get the files

- **[Download the book (EPUB)](https://framey666.github.io/DCC-Field-Guide/files/dcc-field-guide.epub)**, for Kindle, Apple Books, Kobo and other e-readers.
- **[Download the concise edition (EPUB)](https://framey666.github.io/DCC-Field-Guide/files/dcc-field-guide-concise.epub)**: about an hour's read, on carrying a control from Def Stan 05-138 and the CAF down to a setting, and back.
- [Get the files](https://framey666.github.io/DCC-Field-Guide/get-the-files/) on the website says how to put it on a Kindle.
- Or [read it online](https://framey666.github.io/DCC-Field-Guide/).

## Licence

- Book text (chapters, outline, README, images): [CC BY 4.0](LICENSE-CONTENT.md).
- Scripts and other code: [MIT](LICENSE).

## Website

The book is published with GitHub Pages at <https://framey666.github.io/DCC-Field-Guide/>. The chapter files in `chapters/` are the source; the site is built from them with MkDocs Material.

Diagrams stay as Mermaid text in the chapters. At build time `npm run diagrams` draws each one to a static SVG under `chapters/assets/diagrams/` (not committed), and `hooks/static_diagrams.py` swaps each Mermaid block for its picture. The published site loads no outside scripts or fonts.

To build it locally:

```
pip install -r requirements-docs.txt
npm ci
npm run diagrams
mkdocs serve
```

The e-book is made from the same chapters, after the site is built:

```
npm run epub-pictures
mkdocs build --strict
python tools/epub/build-epub.py
python -m epubcheck site/files/dcc-field-guide.epub
```

The concise edition has its own chapters, in `concise/`, and its own settings, in `concise/book.yml`. Build it with `python tools/epub/build-epub.py --book concise/book.yml`.

Both land in `site/files/`, so `mkdocs serve` won't have them. The last line checks the file against the EPUB standard and needs Java. The cover is `tools/epub/cover.html`; after editing it, run `npm run epub-pictures -- --cover` and commit the new `cover.jpg` and `cover-concise.jpg`.

`outline.md` is working notes and is not published.
