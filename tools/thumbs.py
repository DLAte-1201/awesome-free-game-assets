"""Make a 480x300 JPEG thumbnail for every asset in site/assets.json.

Uses the page's preview image when it downloads, otherwise a headless Edge screenshot of the page.
Existing thumbnails are kept; delete one to rebuild it. Run: python tools/thumbs.py
"""
import io, json, os, re, subprocess, sys, tempfile, time, urllib.request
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

def screenshot(url):
    shot = os.path.join(tempfile.gettempdir(), "thumb-shot.png")
    if os.path.exists(shot):
        os.remove(shot)
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                    f"--user-data-dir={os.path.join(tempfile.gettempdir(), 'edge-thumbs')}",
                    "--window-size=1280,800", "--virtual-time-budget=8000", f"--screenshot={shot}", url],
                   timeout=60, capture_output=True)
    for _ in range(20):  # Edge may return before the file is written
        if os.path.exists(shot) and os.path.getsize(shot) > 0:
            time.sleep(0.5)
            return Image.open(shot)
        time.sleep(1)
    raise RuntimeError("no screenshot")

def main():
    os.makedirs(OUT, exist_ok=True)
    assets = json.load(open(os.path.join(ROOT, "site", "assets.json"), encoding="utf8"))
    for a in assets:
        path = os.path.join(OUT, slug(a["name"]) + ".jpg")
        if os.path.exists(path):
            continue
        img, how = None, ""
        if a.get("image"):
            try:
                img, how = download(a["image"]), "image"
            except Exception:
                pass
        if img is None:
            try:
                img, how = screenshot(a["url"]), "screenshot"
            except Exception as e:
                print("FAILED", a["name"], e)
                continue
        fit(img).save(path, "JPEG", quality=82, optimize=True, progressive=True)
        print(how.ljust(10), a["name"])

if __name__ == "__main__":
    sys.exit(main())
