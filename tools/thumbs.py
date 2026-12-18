"""Make a 480x300 JPEG thumbnail for every asset in site/assets.json.

Uses the page's preview image when it downloads, otherwise a 2x2 collage of the asset images found on the page
(rendered by headless Edge when the page builds itself with JavaScript), and only as a last resort a page screenshot.
Existing thumbnails are kept; delete one to rebuild it. Run: python tools/thumbs.py
"""
import concurrent.futures as cf, io, json, os, re, subprocess, sys, tempfile, time, urllib.parse, urllib.request
from PIL import Image, ImageFilter, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "thumbs")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SIZE = (480, 300)

def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")

def resize(img, scale):
    resample = Image.NEAREST if scale >= 2 else Image.LANCZOS  # keep pixel art crisp
    return img.resize((max(1, round(img.width * scale)), max(1, round(img.height * scale))), resample)

def fit(img):
    """Show the whole image. Close to 16:10 it fills the frame; otherwise it sits on a blurred copy of itself."""
    img = img.convert("RGB")
    fill = max(SIZE[0] / img.width, SIZE[1] / img.height)
    if abs((img.width / img.height) / (SIZE[0] / SIZE[1]) - 1) < 0.12:
        big = resize(img, fill)
        left, top = (big.width - SIZE[0]) // 2, (big.height - SIZE[1]) // 2
        return big.crop((left, top, left + SIZE[0], top + SIZE[1]))
    back = img.resize((max(SIZE[0], round(img.width * fill)), max(SIZE[1], round(img.height * fill))), Image.BILINEAR)
    left, top = (back.width - SIZE[0]) // 2, (back.height - SIZE[1]) // 2
    back = back.crop((left, top, left + SIZE[0], top + SIZE[1])).filter(ImageFilter.GaussianBlur(18))
    back = ImageEnhance.Brightness(back).enhance(0.55)
    front = resize(img, min(SIZE[0] / img.width, SIZE[1] / img.height))
    back.paste(front, ((SIZE[0] - front.width) // 2, (SIZE[1] - front.height) // 2))
    return back

def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        img = Image.open(io.BytesIO(r.read()))
        img.seek(0)  # first frame of a GIF
        return img

def edge(args, timeout=90):
    return subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                           f"--user-data-dir={os.path.join(tempfile.gettempdir(), 'edge-thumbs')}", *args],
                          timeout=timeout, capture_output=True, text=True, encoding="utf8", errors="replace")

SKIP = re.compile(r"logo|icon|avatar|favicon|badge|flag|emoji|button|kofi|patreon|paypal|banner-ad|spinner|blank|pixel\.gif", re.I)

def page_images(url, use_edge=True):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130"})
        html = urllib.request.urlopen(req, timeout=20).read().decode("utf8", "replace")
    except Exception:
        html = ""
    found = re.findall(r"""(?:src|data-src|data-lazy_src|srcset|href|content)=["']([^"' ]+?\.(?:jpe?g|png|webp|gif)(?:\?[^"' ]*)?)""", html, re.I)
    if len(found) < 3 and use_edge:  # page builds itself with JavaScript: read the rendered DOM
        try:
            html = edge(["--virtual-time-budget=12000", "--dump-dom", url]).stdout
            found = re.findall(r"""(?:src|data-src|srcset|content)=["']([^"' ]+?\.(?:jpe?g|png|webp|gif)(?:\?[^"' ]*)?)""", html, re.I)
        except Exception:
            pass
    out = []
    for f in found:
        f = urllib.parse.urljoin(url, f.replace("&amp;", "&"))
        if not SKIP.search(f) and f not in out:
            out.append(f)
    return out

def collage(url, use_edge=True):
    tiles = []
    for src in page_images(url, use_edge)[:24]:
        try:
            img = download(src).convert("RGB")
        except Exception:
            continue
        if img.width < 180 or img.height < 110 or not 0.5 <= img.width / img.height <= 2.6:
            continue
        if any(abs(img.width - t.width) < 2 and abs(img.height - t.height) < 2 and img.resize((8, 8)).tobytes() == t.resize((8, 8)).tobytes() for t in tiles):
            continue  # same picture in another size
        tiles.append(img)
        if len(tiles) == 4:
            break
    if not tiles:
        return None
    if len(tiles) < 4:
        return tiles[0]
    w, h = SIZE[0] // 2, SIZE[1] // 2
    sheet = Image.new("RGB", SIZE, (12, 9, 21))
    for i, t in enumerate(tiles):
        scale = max(w / t.width, h / t.height)
        t = resize(t, scale)
        left, top = (t.width - w) // 2, (t.height - h) // 2
        sheet.paste(t.crop((left, top, left + w, top + h)), ((i % 2) * w, (i // 2) * h))
    return sheet

def screenshot(url):
    shot = os.path.join(tempfile.gettempdir(), "thumb-shot.png")
    if os.path.exists(shot):
        os.remove(shot)
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                    f"--user-data-dir={os.path.join(tempfile.gettempdir(), 'edge-thumbs')}",
                    "--window-size=1280,800", "--virtual-time-budget=15000", f"--screenshot={shot}", url],
                   timeout=90, capture_output=True)
    for _ in range(45):  # Edge may return before the file is written
        if os.path.exists(shot) and os.path.getsize(shot) > 0:
            time.sleep(0.5)
            return Image.open(shot)
        time.sleep(1)
    raise RuntimeError("no screenshot")

def quick(a, path):
    """Preview image or a collage from the raw page. Safe to run in parallel (no browser)."""
    img, how = None, ""
    if a.get("image"):
        try:
            img, how = download(a["image"]), "image"
        except Exception:
            pass
    if img is None:
        img = collage(a["url"], use_edge=False)
        how = "collage" if img else how
    if img is not None:
        fit(img).save(path, "JPEG", quality=82, optimize=True, progressive=True)
    return how

def main():
    os.makedirs(OUT, exist_ok=True)
    assets = json.load(open(os.path.join(ROOT, "site", "assets.json"), encoding="utf8"))
    todo = [(a, os.path.join(OUT, slug(a["name"]) + ".jpg")) for a in assets]
    todo = [(a, p) for a, p in todo if not os.path.exists(p)]
    print(len(todo), "to make", flush=True)
    with cf.ThreadPoolExecutor(12) as ex:
        for (a, _), how in zip(todo, ex.map(lambda t: quick(*t), todo)):
            print((how or "later").ljust(10), a["name"], flush=True)
    for a, path in todo:  # the browser steps run one at a time
        if os.path.exists(path):
            continue
        img, how = collage(a["url"]), "collage"
        if img is None:
            try:
                img, how = screenshot(a["url"]), "screenshot"
            except Exception as e:
                print("FAILED", a["name"], e, flush=True)
                continue
        fit(img).save(path, "JPEG", quality=82, optimize=True, progressive=True)
        print(how.ljust(10), a["name"], flush=True)

if __name__ == "__main__":
    sys.exit(main())
