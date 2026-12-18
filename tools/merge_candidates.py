"""Merge candidates/*.md rows into README.md after checking them.

Drops duplicates and dead links. On itch.io pages the "Asset license" field wins over the worker's tag, and a CC0
claim without proof becomes "Check page". Run: python -I tools/merge_candidates.py
"""
import concurrent.futures as cf, glob, html, os, re, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROW = re.compile(r"^\| \[(.+?)\]\((https?://[^)\s]+)\) \| (.+?) \| (.+?) \|\s*$")
TAGS = ["CC0", "CC BY", "CC BY-SA, credit required", "Free, no redistribution", "Free, non-commercial", "Free",
        "Varies", "Check page"]

def norm(u):
    return re.sub(r"^https?://(www\.)?", "", u.strip()).rstrip("/").lower()

def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")

def fetch(url):
    code = 0
    for wait in (0, 5, 15, 30):  # itch.io answers 429 to fast clients: retry, never count it as alive
        time.sleep(wait)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.status, r.read(600_000).decode("utf8", "replace")
        except urllib.error.HTTPError as e:
            code = e.code
            if code != 429:
                break
        except Exception:
            return 0, ""
    return code, ""

def check(row):
    name, url, what, tag = row
    code, page = fetch(url)
    if code in (404, 410, 429):
        return None, f"dead {code}"
    if code == 0:
        return None, "no answer"
    text = html.unescape(re.sub(r"<[^>]+>", " ", page))
    field = re.search(r"Asset license\s+(.{3,60}?(Universal|International|Unported))", text)
    if "itch.io" in url and field:
        f = field.group(1)
        tag = ("CC0" if "Zero" in f else "CC BY-SA, credit required" if "ShareAlike" in f
               else "CC BY" if "Attribution" in f and "NonCommercial" not in f else "Free, non-commercial"
               if "NonCommercial" in f else tag)
    elif tag == "CC0" and not re.search(r"CC0|CC-0|public domain|Creative Commons Zero", text, re.I):
        tag = "Check page"
    if tag not in TAGS:
        tag = "Check page"
    return (name.strip(), url.strip(), what.strip(), tag), "ok"

def main():
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf8").read().replace("\r\n", "\n")
    have = {norm(m.group(2)) for m in map(ROW.match, readme.split("\n")) if m}
    sections = re.findall(r"^## (.+)$", readme, re.M)
    names = {slug(m.group(1)) for m in map(ROW.match, readme.split("\n")) if m}
    todo, seen = {}, set(have)
    for path in sorted(glob.glob(os.path.join(ROOT, "candidates", "*.md"))):
        section = None
        for line in open(path, encoding="utf8").read().replace("\r\n", "\n").split("\n"):
            h = re.match(r"^## (.+)$", line)
            if h:
                section = h.group(1).strip()
                continue
            m = ROW.match(line)
            if not m or section not in sections or norm(m.group(2)) in seen or slug(m.group(1)) in names:
                continue
            if "\u00b7" in line or re.search(r"spriters-resource|models-resource|sounds-resource", line):
                continue
            seen.add(norm(m.group(2)))
            names.add(slug(m.group(1)))
            todo.setdefault(section, []).append(m.groups())
    rows = [(s, r) for s, rs in todo.items() for r in rs]
    print("candidates:", len(rows))
    kept, dropped = {}, 0
    with cf.ThreadPoolExecutor(4) as ex:
        for (s, _), (res, why) in zip(rows, ex.map(lambda x: check(x[1]), rows)):
            if res:
                kept.setdefault(s, []).append(res)
            else:
                dropped += 1
    lines, out, section = readme.split("\n"), [], None
    for i, line in enumerate(lines):
        out.append(line)
        h = re.match(r"^## (.+)$", line)
        if h:
            section = h.group(1).strip()
        if section in kept and line.startswith("|") and not (i + 1 < len(lines) and lines[i + 1].startswith("|")):
            for name, url, what, tag in sorted(kept.pop(section), key=lambda r: r[0].lower()):
                out.append(f"| [{name}]({url}) | {what} | {tag} |")
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf8", newline="\n") as f:
        f.write("\n".join(out))
    print("added:", len(rows) - dropped, "dropped:", dropped)

if __name__ == "__main__":
    main()
