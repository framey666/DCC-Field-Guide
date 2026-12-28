// Turns every Mermaid diagram in chapters/ (the site's docs_dir) into a static SVG file.
//
// Why: the website must work on locked-down networks that block outside
// scripts. Rather than ask the reader's browser to draw diagrams with a
// JavaScript library from the internet, we draw them once, here, at build time.
//
// How it works:
//   1. Find each ```mermaid block in the Markdown under chapters/.
//   2. Name it by a short fingerprint (SHA-256) of its text.
//   3. Draw it to chapters/assets/diagrams/<fingerprint>.svg, unless that file
//      already exists.
// The MkDocs hook in hooks/static_diagrams.py then swaps each block for the
// matching picture. Edit the Mermaid text in the Markdown as usual; the
// fingerprint changes and a fresh picture is drawn next time.
//
// Run with:  npm ci && npm run diagrams

import { mkdir, writeFile, access } from "node:fs/promises";
import path from "node:path";
import puppeteer from "puppeteer";
import { renderMermaid } from "@mermaid-js/mermaid-cli";
import { DOCS, findDiagrams, mermaidConfig } from "./diagrams.mjs";

const OUT = path.join(DOCS, "assets", "diagrams");

async function exists(file) {
  try {
    await access(file);
    return true;
  } catch {
    return false;
  }
}

const diagrams = await findDiagrams();

await mkdir(OUT, { recursive: true });
const todo = [];
for (const [id, d] of diagrams) {
  if (!(await exists(path.join(OUT, `${id}.svg`)))) todo.push([id, d]);
}
console.log(`${diagrams.size} diagrams found, ${todo.length} to draw.`);

if (todo.length > 0) {
  // --no-sandbox: some CI runners block Chrome's sandbox. We only ever load
  // our own diagram text from this repository, never a web page.
  const browser = await puppeteer.launch({
    headless: true,
    args: ["--no-sandbox", "--disable-setuid-sandbox"],
  });
  try {
    for (const [id, d] of todo) {
      const { data } = await renderMermaid(browser, d.source, "svg", {
        mermaidConfig,
        backgroundColor: "white",
        svgId: `d-${id}`,
      });
      await writeFile(path.join(OUT, `${id}.svg`), data);
      console.log(`  drew ${id}.svg  (from ${d.where})`);
    }
  } finally {
    await browser.close();
  }
}
