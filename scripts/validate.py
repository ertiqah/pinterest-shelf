"""Check shelf.json: shape, fields and hosts. Exit 1 on any problem."""
import json, re, sys
from urllib.parse import urlparse

PAGE_KEY = re.compile(r"^[a-z0-9.-]+\.[a-z]{2,}(/[^\s]*)?$")
PIN_ID = re.compile(r"^\d{5,25}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FIELDS = {"pin", "pin_url", "image", "title", "date"}

def https_host(url):
    u = urlparse(url)
    return u.hostname if u.scheme == "https" else None

def main(path):
    data = json.load(open(path, encoding="utf-8"))
    errs = []
    if set(data) - {"updated", "profile", "pages"}:
        errs.append(f"unexpected top-level keys: {sorted(set(data) - {'updated', 'profile', 'pages'})}")
    pages = data.get("pages")
    if not isinstance(pages, dict):
        errs.append("pages is not an object")
        pages = {}
    for key, e in pages.items():
        where = f"pages[{key!r}]"
        if not PAGE_KEY.match(key):
            errs.append(f"{where}: bad page key")
        if not isinstance(e, dict):
            errs.append(f"{where}: not an object"); continue
        if set(e) - FIELDS:
            errs.append(f"{where}: unexpected fields {sorted(set(e) - FIELDS)}")
        pin = str(e.get("pin", ""))
        if not PIN_ID.match(pin):
            errs.append(f"{where}: bad pin id")
        if e.get("pin_url") != f"https://www.pinterest.com/pin/{pin}/":
            errs.append(f"{where}: pin_url must be https://www.pinterest.com/pin/<pin>/")
        if https_host(str(e.get("image", ""))) != "i.pinimg.com":
            errs.append(f"{where}: image must be https on i.pinimg.com")
        t = e.get("title")
        if not isinstance(t, str) or not t.strip() or len(t) > 300 or "<" in t:
            errs.append(f"{where}: bad title")
        if "date" in e and not DATE.match(str(e["date"])):
            errs.append(f"{where}: bad date")
    for err in errs:
        print(err)
    print(f"{len(pages)} pages, {len(errs)} problems")
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "shelf.json"))
