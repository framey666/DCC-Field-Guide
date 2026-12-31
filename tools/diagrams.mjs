// Shared by the website's drawing script (tools/render-diagrams.mjs) and the
// e-book's (tools/epub/render-pictures.mjs): how diagrams look, how they are
// named, and how they are found in the chapters.

import { createHash } from "node:crypto";
import { readdir, readFile } from "node:fs/promises";
import path from "node:path";

export const DOCS = "chapters";

// Plain SVG text labels (not HTML inside the SVG), so the pictures display
// the same as an <img>, in any browser, and in print.
// Colours match the site palette (chapters/assets/css/site.css): forest-green
// borders and lines on pale sage boxes, dark text. The picture keeps a
// white background so it reads the same in light and dark mode.
export const mermaidConfig = {
  theme: "base",
  themeVariables: {
    background: "#ffffff",
    primaryColor: "#eaf3ec",
    primaryBorderColor: "#2c7a52",
    primaryTextColor: "#18241e",
    secondaryColor: "#fbf3e8",
    secondaryBorderColor: "#9a5a18",
    tertiaryColor: "#f4f6f0",
    tertiaryBorderColor: "#8a998f",
    lineColor: "#3f5a4b",
    textColor: "#18241e",
    edgeLabelBackground: "#ffffff",
    clusterBkg: "#f2f6ef",
    clusterBorder: "#b8cbbd",
    fontSize: "15px",
  },
  securityLevel: "strict",
  htmlLabels: false,
  flowchart: { htmlLabels: false },
};

// Bump when mermaidConfig changes, so every picture is drawn again.
// Must match DRAWING_STYLE in hooks/static_diagrams.py.
const DRAWING_STYLE = "style-3";

// Must match fingerprint() in hooks/static_diagrams.py.
export function fingerprint(source) {
  const text = source.replace(/\r\n/g, "\n").trim();
  return createHash("sha256")
    .update(`${DRAWING_STYLE}\n${text}`, "utf8")
    .digest("hex")
    .slice(0, 16);
}

// Same rule as the hook: a fence line of ```mermaid, the diagram, then ```.
const FENCE = /^```mermaid[ \t]*\n([\s\S]*?)\n```[ \t]*$/gm;

async function markdownFiles(dir) {
  const found = [];
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) found.push(...(await markdownFiles(full)));
    else if (entry.name.endsWith(".md")) found.push(full);
  }
  return found.sort();
}

// Every diagram in the chapters: fingerprint -> { source, where }.
// The e-book script also passes the concise edition's folder.
export async function findDiagrams(dirs = [DOCS]) {
  const diagrams = new Map(); // fingerprint -> { source, where }
  const files = [];
  for (const dir of dirs) files.push(...(await markdownFiles(dir)));
  for (const file of files) {
    const text = (await readFile(file, "utf8")).replace(/\r\n/g, "\n");
    for (const match of text.matchAll(FENCE)) {
      const id = fingerprint(match[1]);
      if (!diagrams.has(id)) diagrams.set(id, { source: match[1], where: file });
    }
  }
  return diagrams;
}
