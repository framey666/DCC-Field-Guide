// Draws the e-book's pictures as PNG files, for tools/epub/build-epub.py.
//
// E-readers are fussy about SVG, so the e-book uses PNG. Two kinds:
//   - every Mermaid diagram in the chapters. Ones that come out wide are
//     redrawn top to bottom, so the labels can be read on a small screen;
//   - the line drawings in chapters/assets/art/ that the book uses.
//
// The cover (tools/epub/cover.jpg) is committed, so it looks the same whatever
// fonts the build machine has. To redraw it after editing cover.html:
//     npm run epub-pictures -- --cover
//
// Run with:  npm ci && npm run epub-pictures

import { mkdir, readFile, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import puppeteer from "puppeteer";
import { renderMermaid } from "@mermaid-js/mermaid-cli";
import { DOCS, findDiagrams, mermaidConfig } from "../diagrams.mjs";

const OUT = path.join("build", "epub-pictures");
const ART = ["part-1", "part-2", "part-3", "part-4", "part-5", "pony", "dai"];
const WIDE = 1.5; // width over height, above which a diagram is redrawn tall

const viewport = { width: 1000, height: 800, deviceScaleFactor: 2 };

// --no-sandbox: some CI runners block Chrome's sandbox. We only ever load
// our own files from this repository, never a web page.
const browser = await puppeteer.launch({
  headless: true,
  args: ["--no-sandbox", "--disable-setuid-sandbox"],
});

async function drawDiagram(source) {
  const { data } = await renderMermaid(browser, source, "png", {
    mermaidConfig,
    backgroundColor: "white",
    viewport,
  });
  // A PNG keeps its width and height at fixed places in its header.
  const png = Buffer.from(data);
  return { png, ratio: png.readUInt32BE(16) / png.readUInt32BE(20) };
}

try {
  if (process.argv.includes("--cover")) {
    const page = await browser.newPage();
    await page.setViewport({ width: 1600, height: 2400 });
    await page.goto(pathToFileURL(path.resolve("tools/epub/cover.html")).href);
    const art = await readFile(path.join(DOCS, "assets", "art", "cover.svg"), "utf8");
    await page.$eval("#art", (el, svg) => (el.innerHTML = svg), art);
    await page.screenshot({ path: "tools/epub/cover.jpg", type: "jpeg", quality: 88 });
    console.log("drew tools/epub/cover.jpg");
  }

  await rm(OUT, { recursive: true, force: true });
  await mkdir(OUT, { recursive: true });

  const diagrams = await findDiagrams();
  let turned = 0;
  for (const [id, d] of diagrams) {
    let drawn = await drawDiagram(d.source);
    if (drawn.ratio > WIDE) {
      const tall = d.source.replace(/^(\s*(?:flowchart|graph)[ \t]+)(?:LR|RL)\b/m, "$1TB");
      if (tall !== d.source) {
        const redrawn = await drawDiagram(tall);
        if (redrawn.ratio < drawn.ratio) {
          drawn = redrawn;
          turned += 1;
        }
      }
    }
    await writeFile(path.join(OUT, `${id}.png`), drawn.png);
  }
  console.log(`${diagrams.size} diagrams drawn, ${turned} of them turned from wide to tall.`);

  const page = await browser.newPage();
  await page.setViewport({ width: 600, height: 600, deviceScaleFactor: 2 });
  for (const name of ART) {
    const svg = await readFile(path.join(DOCS, "assets", "art", `${name}.svg`), "utf8");
    await page.setContent(
      `<style>body{margin:0}#a{width:480px}svg{display:block;width:100%}</style><div id="a">${svg}</div>`,
    );
    const el = await page.$("#a");
    await el.screenshot({ path: path.join(OUT, `${name}.png`) });
  }
  console.log(`${ART.length} line drawings drawn.`);
} finally {
  await browser.close();
}
