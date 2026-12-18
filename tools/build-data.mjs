// Builds site/assets.json from the README tables, with each page's og:image as its preview.
// The README stays the single source of truth; run `node tools/build-data.mjs` after editing it.
import { readFileSync, writeFileSync, existsSync } from "node:fs";

const SKIP = new Set(["Contents", "License key", "Browse itch.io", "Other curated lists", "License of this list"]);
const readme = readFileSync(new URL("../README.md", import.meta.url), "utf8");
const old = existsSync("site/assets.json") ? JSON.parse(readFileSync("site/assets.json", "utf8")) : [];
const cached = new Map(old.map((a) => [a.url, a.image]));

const items = [];
let section = null;
for (const line of readme.split(/\r?\n/)) {
  const h = line.match(/^## (.+)/);
  if (h) { section = SKIP.has(h[1].trim()) ? null : h[1].trim(); continue; }
  if (!section) continue;
  const row = line.match(/^\| \[(.+?)\]\((.+?)\) \| (.+?) \| (.+?) \|$/);
  if (row) items.push({ name: row[1], url: row[2], what: row[3], license: row[4], category: section });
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
    a.image = (await ogImage(a.url)) ?? cached.get(a.url) ?? null;
  }));
}
// Prefer the local thumbnail made by tools/thumbs.py: it always loads and shows the whole image.
const slug = (n) => n.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
for (const a of items) {
  const t = `thumbs/${slug(a.name)}.jpg`;
  if (existsSync(`site/${t}`)) a.thumb = t;
}
writeFileSync("site/assets.json", JSON.stringify(items, null, 1));
console.log(`${items.length} assets, ${items.filter((a) => a.image).length} with a preview image`);
for (const a of items.filter((a) => !a.image)) console.log("no image:", a.name);
