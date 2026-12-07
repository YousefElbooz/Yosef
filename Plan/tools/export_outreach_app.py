r"""
Export the LinkedIn engagement plan, the network analysis and the guide for the Daily Plan app.

Run after build_engagement_plan.py:
    python E:\Yosef\Plan\tools\export_outreach_app.py
    python E:\Yosef\Plan\tools\export_outreach_app.py --export "C:\Users\Yousef\Downloads\Complete_LinkedInDataExport_11-30-2026.zip"

Writes into E:\Yosef\Plan\app:
    outreach.txt   - base64 of a gzipped JSON array, one record per person (the messages repeat a lot, so it's ~15x smaller)
    analysis.json  - counts, top companies, growth, conversations, pending invitations, insights
    guide.json     - the engagement guide as HTML
"""
import argparse
import base64
import csv
import gzip
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

import markdown

sys.path.insert(0, str(Path(__file__).parent))
from build_engagement_plan import TARGETS, target_of  # noqa: E402

PLAN_DIR = Path(r"E:\Yosef\Plan")
PLAN = PLAN_DIR / "LinkedIn_Engagement_Plan.csv"
ALL = PLAN_DIR / "LinkedIn_All_Connections.csv"
GUIDE = PLAN_DIR / "05_Connection_Engagement_Guide.md"
APP = PLAN_DIR / "app"
DEFAULT_EXPORT = r"C:\Users\Yousef\Downloads\Complete_LinkedInDataExport_11-30-2026.zip"

KEYS = {  # app key -> CSV column
    "n": "Name", "co": "Company", "ti": "Title", "cat": "Category", "tier": "Tier", "pr": "Priority",
    "why": "Why", "url": "Profile URL", "mu": "Message URL", "d": "Msg 1 Date", "cd": "Connected On",
    "goal": "Relationship Goal", "tt": "Technical Topics", "nt": "Non-Technical Topics", "gp": "Game Plan",
    "lang": "Suggested Language", "hl": "Headline", "hs": "History", "lt": "Last Talk",
    "dep": "Department", "lv": "Level",
    "m1e": "Message 1 (EN)", "m1a": "Message 1 (AR)", "f1e": "Follow-up 1 (EN)", "f1a": "Follow-up 1 (AR)",
    "f2e": "Follow-up 2 (EN)", "f2a": "Follow-up 2 (AR)",
}


def read(path):
    with open(path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def company_key(c):
    c = re.sub(r"[^\w& ]", " ", c.lower())
    c = re.sub(r"\b(egypt|eg|ltd|llc|inc|co|company|group|s a e|sae)\b", " ", c)
    return re.sub(r"\s+", " ", c).strip()


def people_file(plan):
    out = []
    for r in plan:
        o = {k: (r.get(c) or "").strip() for k, c in KEYS.items()}
        o["pr"] = int(o["pr"] or 0)
        o["lang"] = "en" if o["lang"].lower().startswith("english") else "ar"
        if not o["mu"].startswith("https://www.linkedin.com/"):
            o["mu"] = ""
        if o["hl"] == f"{o['ti']} at {o['co']}":
            o["hl"] = ""  # built from title + company; no need to repeat it
        out.append({k: v for k, v in o.items() if v != ""})
    out.sort(key=lambda o: (o.get("d", "9999"), -o["pr"]))
    raw = json.dumps(out, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    # Artifacts only serve text types, so the gzip goes out as base64 text.
    (APP / "outreach.txt").write_text(base64.b64encode(gzip.compress(raw, 9)).decode("ascii"), encoding="ascii")
    return len(raw)


def invitations(folder):
    path = Path(folder) / "Invitations.csv"
    if not path.exists():
        return {"incoming": 0, "outgoing": 0, "outgoingOld": 0, "incomingList": []}
    rows = read(path)
    def when(s):
        try:
            return datetime.strptime(s.strip(), "%m/%d/%y, %I:%M %p").date()
        except ValueError:
            return None
    inc = [r for r in rows if r["Direction"] == "INCOMING"]
    out = [r for r in rows if r["Direction"] == "OUTGOING"]
    cutoff = date.today() - timedelta(days=21)
    lst = sorted(({"n": r["From"], "url": r["inviterProfileUrl"], "d": (when(r["Sent At"]) or date.min).isoformat()} for r in inc),
                 key=lambda x: x["d"], reverse=True)
    return {"incoming": len(inc), "outgoing": len(out),
            "outgoingOld": sum(1 for r in out if (when(r["Sent At"]) or date.today()) < cutoff),
            "incomingList": lst[:150]}


def nice(iso):
    return datetime.strptime(iso, "%Y-%m-%d").strftime("%a %d %b %Y").replace(" 0", " ") if iso else "-"


def analysis(plan, allc, folder):
    conn_rows = []
    cpath = Path(folder) / "Connections.csv"
    if cpath.exists():
        lines = cpath.read_text(encoding="utf-8-sig").splitlines()
        start = next(i for i, l in enumerate(lines) if l.startswith("First Name"))
        conn_rows = list(csv.DictReader(lines[start:]))
    total = len(conn_rows) or len(allc)
    reasons = Counter(r["In Plan"] for r in allc)
    sched = [r for r in plan if r["Msg 1 Date"]]
    tiers = Counter(r["Tier"] for r in plan)

    targets = []
    for t in TARGETS:
        at = [r for r in allc if target_of(r["Company"]) == t]
        targets.append({"name": t, "total": len(at), "inPlan": sum(1 for r in at if r["In Plan"] == "Yes"),
                        "students": sum(1 for r in at if r["In Plan"] == "No: Student"),
                        "talked": sum(1 for r in at if r["History"] in ("Talked before", "Reply owed"))})
    targets.sort(key=lambda x: -x["total"])

    names, counts = defaultdict(Counter), Counter()
    for r in allc:
        if r["Company"]:
            k = company_key(r["Company"])
            if k:
                counts[k] += 1
                names[k][r["Company"]] += 1
    top = [{"name": names[k].most_common(1)[0][0], "count": c, "target": target_of(names[k].most_common(1)[0][0]) or ""}
           for k, c in counts.most_common(15)]

    by_year, by_month = Counter(), Counter()
    for r in allc:
        d = r["Connected On"]
        if re.match(r"\d{4}-\d{2}-\d{2}", d):
            by_year[d[:4]] += 1
            by_month[d[:7]] += 1
    today = date.today()
    months = []
    y, m = today.year, today.month
    for _ in range(12):
        months.append(f"{y:04d}-{m:02d}")
        y, m = (y, m - 1) if m > 1 else (y - 1, 12)
    months.reverse()

    hist = Counter(r["History"] for r in allc if r["History"])
    owed = sorted((r for r in allc if r["History"] == "Reply owed"), key=lambda r: r["Last Talk"], reverse=True)
    inv = invitations(folder)

    tier_end = {t: max([r["Msg 1 Date"] for r in sched if r["Tier"] == t] or [""]) for t in "AB"}
    per_month = Counter(r["Msg 1 Date"][:7] for r in sched)
    recruiters = sum(1 for r in plan if r["Category"] == "Recruiter / HR")
    target_total = sum(t["total"] for t in targets)
    biggest = targets[0] if targets else None
    noon = next((t for t in targets if t["name"] == "Noon"), None)
    last30 = sum(1 for r in allc if r["Connected On"] >= (today - timedelta(days=30)).isoformat())

    insights = [
        f"{target_total} of your connections work at your 7 target companies. {biggest['name']} is the biggest group "
        f"({biggest['total']}), and {noon['total']} are at Noon." if biggest and noon else "",
        f"{hist.get('Reply owed', 0)} people wrote to you last and never got a reply. They come first in your queue, "
        f"and their message opens with an apology for the late reply." if hist.get("Reply owed") else "",
        f"{hist.get('Talked before', 0)} people have talked with you before. Their message says you're updating them, "
        f"not introducing yourself." if hist.get("Talked before") else "",
        f"{inv['incoming']} people sent you connection requests you haven't answered. Accept the relevant ones (list below)."
        if inv["incoming"] else "",
        f"{inv['outgoingOld']} of your {inv['outgoing']} sent requests are older than 3 weeks. LinkedIn limits how many "
        f"pending requests you can have, so withdraw the old ones (My Network > Manage > Sent)." if inv["outgoingOld"] else "",
        f"Tier A ({tiers.get('A', 0)} people) is done by {nice(tier_end['A'])} and tier B ({tiers.get('B', 0)}) by "
        f"{nice(tier_end['B'])}, at 5 a day, Sunday to Thursday, with the exam weeks off.",
        f"{recruiters} recruiters and HR people are in the plan. Ask them about timelines and what they look for; "
        f"send your CV only when they ask or a role opens.",
        f"{tiers.get('C', 0)} tier-C engineers wait in a pool with no date. Message 1 or 2 a day from it only if "
        f"they work somewhere you'd like to join.",
        f"{reasons.get('No: Student', 0)} connections are students, so they're left out for now. "
        f"{reasons.get('No: No headline', 0)} have no job or headline on LinkedIn.",
        f"You added {last30} connections in the last 30 days.",
    ]
    return {
        "generated": today.isoformat(),
        "totals": {"connections": total, "visible": len(allc), "hidden": max(0, total - len(allc)),
                   "inPlan": len(plan), "scheduled": len(sched), "pool": len(plan) - len(sched),
                   "students": reasons.get("No: Student", 0), "notTech": reasons.get("No: Not tech / not relevant", 0),
                   "noInfo": reasons.get("No: No headline", 0),
                   "withCompany": sum(1 for r in allc if r["Company"])},
        "tiers": dict(tiers),
        "categories": Counter(r["Category"] for r in plan).most_common(),
        "departments": Counter(r["Department"] for r in plan).most_common(10),
        "levels": Counter(r["Level"] for r in plan).most_common(),
        "targets": targets,
        "topCompanies": top,
        "growthYears": sorted(by_year.items()),
        "growthMonths": [[m, by_month.get(m, 0)] for m in months],
        "conversations": {"people": sum(hist.values()), "owed": hist.get("Reply owed", 0),
                          "talked": hist.get("Talked before", 0), "noReply": hist.get("No reply yet", 0),
                          "owedList": [{"n": r["Name"], "co": r["Company"], "url": r["Profile URL"],
                                        "mu": r["Message URL"], "lt": r["Last Talk"], "plan": r["In Plan"] == "Yes"}
                                       for r in owed]},
        "invitations": inv,
        "schedule": {"tierAEnd": tier_end["A"], "tierBEnd": tier_end["B"], "perMonth": sorted(per_month.items())},
        "insights": [s for s in insights if s],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export", default=DEFAULT_EXPORT, help="LinkedIn data export folder (for invitations)")
    args = ap.parse_args()
    plan, allc = read(PLAN), read(ALL)
    size = people_file(plan)
    (APP / "analysis.json").write_text(json.dumps(analysis(plan, allc, args.export), ensure_ascii=False), encoding="utf-8")
    md = GUIDE.read_text(encoding="utf-8")
    md = md.split("\n---\n", 1)[1] if "\n---\n" in md else md
    (APP / "guide.json").write_text(json.dumps({"html": markdown.markdown(md, extensions=["tables"])}, ensure_ascii=False),
                                    encoding="utf-8")
    print(f"{len(plan)} people: {size // 1024} KB of JSON -> outreach.txt {(APP / 'outreach.txt').stat().st_size // 1024} KB; "
          f"analysis.json {(APP / 'analysis.json').stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
