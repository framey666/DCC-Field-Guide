# DCC-Field-Guide

## Licence

- Book text (chapters, outline, README, images): [CC BY 4.0](LICENSE-CONTENT.md).
- Scripts and other code: [MIT](LICENSE).

## Website

The book is published with GitHub Pages at <https://framey666.github.io/DCC-Field-Guide/> (once switched on). The chapter files in `chapters/` are the source; the site is built from them with MkDocs Material.

Diagrams stay as Mermaid text in the chapters. At build time `npm run diagrams` draws each one to a static SVG under `chapters/assets/diagrams/` (not committed), and `hooks/static_diagrams.py` swaps each Mermaid block for its picture. The published site loads no outside scripts or fonts.

To build it locally:

```
pip install -r requirements-docs.txt
npm ci
npm run diagrams
mkdocs serve
```

`outline.md` is working notes and is not published.
