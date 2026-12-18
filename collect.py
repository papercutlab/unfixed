"""Collects the most-wanted GitHub issues, open and recently solved, into data.js.

Usage: python collect.py [min_reactions] [path_to_gh]
Uses only the official GitHub API through the GitHub CLI (gh must be logged in).
"""
import datetime
import json
import re
import subprocess
import sys
import time
from pathlib import Path

MIN = int(sys.argv[1]) if len(sys.argv) > 1 else 100
GH = sys.argv[2] if len(sys.argv) > 2 else "gh"
HERE = Path(__file__).resolve().parent
TODAY = datetime.datetime.now(datetime.timezone.utc).date()
SOLVED_DAYS = 90

QUERY = """query($q:String!,$after:String){
 rateLimit{remaining resetAt}
 search(query:$q,type:ISSUE,first:50,after:$after){
  issueCount pageInfo{hasNextPage endCursor}
  nodes{... on Issue{number title url createdAt closedAt issueType{name}
   comments{totalCount} up:reactions(content:THUMBS_UP){totalCount}
   labels(first:10){nodes{name}}
   repository{nameWithOwner stargazerCount isArchived primaryLanguage{name}}
   timelineItems(last:1,itemTypes:[CLOSED_EVENT]){nodes{... on ClosedEvent{closer{__typename
    ... on PullRequest{number merged author{login __typename} repository{nameWithOwner}}
    ... on Commit{oid author{user{login}} repository{nameWithOwner}}}}}}}}}}"""

# Not software problems: blogs, interview questions, reaction tests, guest books, announcements.
NOISE = re.compile(r"blog|interview|awesome|reactions$|daily-question|git-github|/(notes?|articles?|weekly)$"
                   r"|hello-world|claudes-c-compiler|roadmap$|^monyhar/", re.I)
NOISE_TITLE = re.compile(r"\broadmap\b|happy new year|^endorse:|is here!|known malicious actor|development pause|^\[?announcements?\b|your blogs here", re.I)
SKIP = {l.strip() for l in (HERE / "skip.txt").read_text(encoding="utf-8").splitlines() if l.strip() and l[0] != "#"}


def call(q, after=None):
    cmd = [GH, "api", "graphql", "-f", "query=" + QUERY, "-f", "q=" + q]
    if after:
        cmd += ["-f", "after=" + after]
    error = ""
    for attempt in range(6):
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        if r.returncode == 0:
            d = json.loads(r.stdout)["data"]
            if d["rateLimit"]["remaining"] < 20:
                raise SystemExit("rate limit almost used up, resets " + d["rateLimit"]["resetAt"])
            return d["search"]
        error = r.stderr.strip()[:300]
        time.sleep(5 * (attempt + 1))
    raise SystemExit("GitHub API failed: " + error)


def collect(base, lo, hi, out):
    """GitHub returns at most 1000 hits per search, so larger ranges are split."""
    span = f"{lo}..{hi}" if hi else f">={lo}"
    q = f"{base} is:issue is:public archived:false reactions:{span}"
    page = call(q)
    n = page["issueCount"]
    if n > 1000 and (hi is None or hi > lo):
        mid = lo * 2 if hi is None else (lo + hi) // 2
        collect(base, lo, mid, out)
        collect(base, mid + 1, hi, out)
        return
    print(f"{base} reactions {span}: {n}", flush=True)
    while True:
        for i in page["nodes"]:
            if i:
                out[i["url"]] = i
        if not page["pageInfo"]["hasNextPage"]:
            return
        page = call(q, page["pageInfo"]["endCursor"])


BUG = re.compile(r"\bbug\b|crash|\berrors?\b|\bfail|broken|not work|doesn.?t|does not|unable to|\bcan.?t\b|cannot"
                 r"|\bslow|stuck|hang(s|ing)?\b|freez|time[sd]? ?out|leak|regression|wrong|incorrect|missing|high cpu", re.I)
WISH = re.compile(r"feature|support|allow|\badd\b|request|proposal|option|\brfc\b|implement|tracking|ability|provide"
                  r"|make |custom|wishlist|\bfr\b|introduce|enable|integrat|\bport\b|version|better|improve|should", re.I)


def kind(i):
    """The project's own type and labels first, the title only if those say nothing."""
    own = " ".join([(i["issueType"] or {}).get("name", "")] + [x["name"] for x in i["labels"]["nodes"]])
    if re.search(r"\bbugs?\b|regression|crash|defect", own, re.I):
        return "bug"
    if re.search(r"feature|enhancement|proposal|suggestion|request|idea", own, re.I):
        return "wish"
    if BUG.search(i["title"]):
        return "bug"
    return "wish" if WISH.search(i["title"]) else "other"


def solver(i):
    """Login and link, only if GitHub itself records which merged change closed the issue."""
    nodes = i["timelineItems"]["nodes"]
    c = (nodes[0] or {}).get("closer") if nodes else None
    if not c:
        return "", ""
    repo = "https://github.com/" + c["repository"]["nameWithOwner"]
    if c["__typename"] == "PullRequest" and c["merged"]:
        a = c["author"] or {}
        return (a.get("login", "") if a.get("__typename") == "User" else ""), f"{repo}/pull/{c['number']}"
    if c["__typename"] == "Commit":
        user = (c["author"] or {}).get("user") or {}
        return user.get("login", ""), f"{repo}/commit/{c['oid']}"
    return "", ""


def keep(i):
    r = i["repository"]
    return not (r["isArchived"] or NOISE.search(r["nameWithOwner"]) or NOISE_TITLE.search(i["title"])
                or f"{r['nameWithOwner']}#{i['number']}" in SKIP)


def row(i):
    r = i["repository"]
    repos.setdefault(r["nameWithOwner"], [r["nameWithOwner"], r["stargazerCount"], (r["primaryLanguage"] or {}).get("name", "")])
    return [r["nameWithOwner"], i["number"], i["title"], i["up"]["totalCount"], i["comments"]["totalCount"],
            i["createdAt"][:10], kind(i)]


still_open, closed, repos = {}, {}, {}
collect("is:open", MIN, None, still_open)
since = (TODAY - datetime.timedelta(days=SOLVED_DAYS)).isoformat()
collect(f"is:closed reason:completed closed:>={since}", MIN, None, closed)
issues = sorted((row(i) for i in still_open.values() if keep(i)), key=lambda x: -x[3])
solved = sorted((row(i) + [i["closedAt"][:10], *solver(i)] for i in closed.values() if keep(i)), key=lambda x: x[7], reverse=True)

target = HERE / "data.js"
if target.exists():
    old = json.loads(target.read_text(encoding="utf-8")[len("window.UNFIXED="):].rstrip().rstrip(";"))
    if old["min"] == MIN and len(issues) < 0.8 * len(old["issues"]):
        raise SystemExit(f"only {len(issues)} open issues, last time {len(old['issues'])}: keeping the old data")
data = {"date": TODAY.isoformat(), "min": MIN, "days": SOLVED_DAYS, "repos": list(repos.values()), "issues": issues, "solved": solved}
text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
target.write_text("window.UNFIXED=" + text + ";\n", encoding="utf-8", newline="\n")
kinds = {k: sum(x[6] == k for x in issues) for k in ("bug", "wish", "other")}
print(f"open {len(issues)} {kinds}, solved {len(solved)}, with a known solver {sum(bool(x[8]) for x in solved)}, projects {len(repos)}")
