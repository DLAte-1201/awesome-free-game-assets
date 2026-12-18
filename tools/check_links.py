"""Check every README link. A 429 is retried, never counted as alive. Run: python -I tools/check_links.py"""
import concurrent.futures as cf, os, re, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def status(url):
    code = 0
    for wait in (0, 5, 15, 30):
        time.sleep(wait)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status
        except urllib.error.HTTPError as e:
            code = e.code
            if code != 429:
                return code
        except Exception:
            code = 0
    return code

if __name__ == "__main__":
    text = open(os.path.join(ROOT, "README.md"), encoding="utf8").read()
    urls = sorted(set(re.findall(r"^\| \[.+?\]\((https?://[^)\s]+)\)", text, re.M)))
    itch = [u for u in urls if "itch.io" in u]
    rest = [u for u in urls if "itch.io" not in u]
    # itch.io limits fast clients, so it gets its own small pool
    with cf.ThreadPoolExecutor(3) as a, cf.ThreadPoolExecutor(12) as b:
        jobs = {a.submit(status, u): u for u in itch} | {b.submit(status, u): u for u in rest}
        for j in cf.as_completed(jobs):
            if j.result() != 200:
                print(j.result(), jobs[j], flush=True)
    print("checked", len(urls), flush=True)
