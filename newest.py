"""Before a run: take data.js and hist.json from the live page if they are newer than the ones in the repository."""
import datetime
import json
import urllib.request
from pathlib import Path

SITE = "https://papercutlab.github.io/unfixed/"
HERE = Path(__file__).resolve().parent


def fetch(name):
    try:
        with urllib.request.urlopen(SITE + name, timeout=60) as r:
            return r.read().decode("utf-8")
    except Exception as e:  # first run, or the page is down
        print(name, "not taken from the page:", e)
        return None


def data_date(text):
    d = json.loads(text[len("window.UNFIXED="):].rstrip().rstrip(";"))
    return d["date"] if len(d["issues"][0]) > 7 else ""  # older format without trending


def hist_end(text):
    h = json.loads(text)
    n = max((len(v) for v in h["rows"].values()), default=0)
    return datetime.date.fromisoformat(h["start"]) + datetime.timedelta(days=n - 1)


for name, when in (("data.js", data_date), ("hist.json", hist_end)):
    live, local = fetch(name), HERE / name
    try:
        newer = live and (not local.exists() or when(live) > when(local.read_text(encoding="utf-8")))
    except (ValueError, KeyError, IndexError):
        newer = False
    if newer:
        local.write_text(live, encoding="utf-8", newline="\n")
    print(name, "from the page" if newer else "from the repository")
