"""Writes the "This week" part of README.md from data.js."""
import datetime
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = "https://papercutlab.github.io/unfixed/"
d = json.loads((HERE / "data.js").read_text(encoding="utf-8")[len("window.UNFIXED="):].rstrip().rstrip(";"))
today = datetime.date.fromisoformat(d["date"])


def years(a, b):
    return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days / 365.25


def cell(text):
    return text.replace("|", "\\|").replace("<", "&lt;").replace("\n", " ").strip()


def link(i):
    t = cell(i[2])
    t = t if len(t) <= 72 else t[:70].rstrip() + "…"
    return f"[{t}]({SITE}#{i[0]}/{i[1]})"


rising = sorted((i for i in d["issues"] if i[7]), key=lambda i: (-i[7], -i[3]))[:5]
week_ago = (today - datetime.timedelta(days=7)).isoformat()
fixed = [i for i in d["solved"] if i[7] >= week_ago] or d["solved"][:20]
fixed = sorted(fixed, key=lambda i: -(years(i[5], i[7]) + (3 if i[8] else 0)))[:3]
help_ = sorted((i for i in d["issues"] if i[9] and i[6] != "other"), key=lambda i: -i[3])[:3]

lines = [f"_Updated {d['date']}: {len(d['issues']):,} open issues with {d['min']}+ reactions in "
         f"{len({i[0] for i in d['issues']}):,} projects, {len(d['solved']):,} solved in the last {d['days']} days._", "",
         "**Rising fastest** (new reactions in 7 days)", "", "| | Issue | Project |", "|--:|---|---|"]
lines += [f"| +{i[7]:,} | {link(i)} | {i[0]} |" for i in rising]
lines += ["", "**Finally fixed**", "", "| Waited | Issue | Project | Fixed by |", "|--:|---|---|---|"]
lines += [f"| {years(i[5], i[7]):.1f} years | {link(i)} | {i[0]} | {f'[@{i[8]}](https://github.com/{i[8]})' if i[8] else ''} |" for i in fixed]
lines += ["", "**Help wanted, nobody assigned**", "", "| Reactions | Issue | Project |", "|--:|---|---|"]
lines += [f"| {i[3]:,} | {link(i)} | {i[0]} |" for i in help_]
block = "<!-- week -->\n" + "\n".join(lines) + "\n<!-- /week -->"

readme = HERE / "README.md"
text = readme.read_text(encoding="utf-8")
text = re.sub(r"<!-- week -->.*?<!-- /week -->", lambda m: block, text, flags=re.S)
readme.write_text(text, encoding="utf-8", newline="\n")
print(block)
