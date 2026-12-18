// Builds site/assets.json from the README tables, with each page's og:image as its preview, plus the plain text lists
// for AI agents: site/llms.txt (index) and site/llms/<category>.txt.
// The README stays the single source of truth; run `node tools/build-data.mjs` after editing it.
import { readFileSync, writeFileSync, existsSync, mkdirSync } from "node:fs";

const SKIP = new Set(["Contents", "Use it with an AI agent", "License key", "Browse itch.io", "Other curated lists", "License of this list"]);
const readme = readFileSync(new URL("../README.md", import.meta.url), "utf8");
const old = existsSync("site/assets.json") ? JSON.parse(readFileSync("site/assets.json", "utf8")) : [];
const cached = new Map(old.map((a) => [a.url, a.image]));

// What each license tag allows. null = read the creator's page.
const RIGHTS = {
  "CC0": { commercial: true, credit: false, redistribute: true },
  "CC BY": { commercial: true, credit: true, redistribute: true },
  "CC BY-SA, credit required": { commercial: true, credit: true, redistribute: true },
  "CC0 or CC BY, per model": { commercial: true, credit: null, redistribute: true },
  "Free, no redistribution": { commercial: true, credit: null, redistribute: false },
  "Free, non-commercial": { commercial: false, credit: null, redistribute: null },
};
const UNKNOWN = { commercial: null, credit: null, redistribute: null };
// Pages whose own preview image is blank, an error or a bot check: the site draws a cover instead.
const NO_IMAGE = new Set(["ghosthack-free-sample-packs", "smithsonian-3d-digitization", "incompetech-kevin-macleod", "peritune", "signature-sounds", "teknoaxe"]);

const slug = (n) => n.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
const items = [];
let section = null;
for (const line of readme.split(/\r?\n/)) {
  const h = line.match(/^## (.+)/);
  if (h) { section = SKIP.has(h[1].trim()) ? null : h[1].trim(); continue; }
  if (!section) continue;
  const row = line.match(/^\| \[(.+?)\]\((.+?)\) \| (.+?) \| (.+?) \|$/);
  if (row) items.push({ name: row[1], url: row[2], what: row[3], license: row[4], category: section, ...(RIGHTS[row[4]] ?? UNKNOWN) });
}

async function ogImage(url) {
  try {
    const res = await fetch(url, { headers: { "user-agent": "Mozilla/5.0" }, signal: AbortSignal.timeout(15000) });
    const html = await res.text();
    const m = html.match(/<meta[^>]+property=["']og:image["'][^>]+content=["']([^"']+)["']/i)
      || html.match(/<meta[^>]+content=["']([^"']+)["'][^>]+property=["']og:image["']/i);
    if (m) return new URL(m[1].replace(/&amp;/g, "&"), url).href;
    // itch.io creator pages have no og:image: use the cover of their first listed pack.
    const cover = html.match(/https:\/\/img\.itch\.zone\/[^"'\s)]+/);
    return cover ? cover[0] : null;
  } catch { return null; }
}

for (let i = 0; i < items.length; i += 8) {
  await Promise.all(items.slice(i, i + 8).map(async (a) => {
    // A pack that already has a thumbnail needs no request, so a deploy takes seconds.
    const done = existsSync(`site/thumbs/${slug(a.name)}.jpg`);
    a.image = (done ? null : await ogImage(a.url)) ?? cached.get(a.url) ?? null;
  }));
}
// Prefer the local thumbnail made by tools/thumbs.py: it always loads and shows the whole image.
for (const a of items) {
  const t = `thumbs/${slug(a.name)}.jpg`;
  if (existsSync(`site/${t}`)) a.thumb = t;
  if (NO_IMAGE.has(slug(a.name))) a.image = null;
}
writeFileSync("site/assets.json", JSON.stringify(items, null, 1));

const SITE = "https://awesome-free-game-assets.vercel.app";
const cats = [...new Set(items.map((a) => a.category))];
mkdirSync("site/llms", { recursive: true });
for (const c of cats) {
  const rows = items.filter((a) => a.category === c).map((a) => `${a.name} | ${a.license} | ${a.what} | ${a.url}`);
  writeFileSync(`site/llms/${slug(c)}.txt`, `# ${c}\nname | license | what | page\n\n${rows.join("\n")}\n`);
}
writeFileSync("site/llms.txt", `# Awesome Free Game Assets

> ${items.length} free game asset packs with the license of each one. Links go to the creators' pages; no files are hosted here.

Pick the category you need and read only that list. Each line is: name | license | what | page.

## Lists

${cats.map((c) => `- [${c}](${SITE}/llms/${slug(c)}.txt): ${items.filter((a) => a.category === c).length} packs`).join("\n")}

## Data

- [assets.json](${SITE}/assets.json): every pack with name, url, what, category, license, and commercial, credit, redistribute (true, false, or null when the creator's page must be read)

## Rules

- For a game that will be sold, use packs with commercial = true: CC0, CC BY, CC BY-SA, or "Free, no redistribution".
- CC BY and CC BY-SA need a credit line in the game. Keep a CREDITS file with name, author, license and page.
- "Free, no redistribution" files may ship inside a game, but must not sit in a public repository.
- Open the creator's page and confirm the license before using a pack. That page is the final word.
`);
console.log(`${items.length} assets, ${items.filter((a) => a.image).length} with a preview image`);
for (const a of items.filter((a) => !a.image)) console.log("no image:", a.name);
