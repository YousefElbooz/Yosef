r"""
Turn LinkedIn's official Connections.csv export into a prioritized outreach sheet
with Department, Level and a 5-per-day follow-up plan.

Usage (PowerShell):
    python E:\Yosef\Plan\tools\enrich_connections.py "C:\path\to\Connections.csv"
    python E:\Yosef\Plan\tools\enrich_connections.py "C:\path\to\Connections.csv" --start 2026-11-30 --per-day 5

Output: E:\Yosef\Plan\LinkedIn_Connections_Plan.csv   (opens in Excel)
"""
import argparse
import csv
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

OUT = Path(r"E:\Yosef\Plan\LinkedIn_Connections_Plan.csv")

TARGET_COMPANIES = {
    "Noon": ["noon"],
    "Siemens": ["siemens"],
    "_VOIS": ["_vois", "vois", "vodafone intelligent", "vodafone"],
    "Ejada": ["ejada"],
    "Amazon": ["amazon", "aws"],
    "Google": ["google"],
    "Microsoft": ["microsoft"],
}

# Order matters: first match wins.
DEPARTMENTS = [
    ("Leadership / Founder", r"\bceo\b|\bcto\b|\bcoo\b|founder|chief|vice president|\bvp\b"),
    ("Recruiting / HR", r"recruit|talent|\bhr\b|human resource|people partner|sourcer|acquisition"),
    ("DevOps / Cloud / SRE", r"devops|dev ops|\bsre\b|site reliability|cloud|platform engineer|infrastructure|kubernetes|\bops\b"),
    ("Testing / QA", r"\bqa\b|quality|test|sdet|automation engineer"),
    ("Security", r"secur|cyber|penetration|\bsoc\b"),
    ("Data / AI / ML", r"data|machine learning|\bml\b|\bai\b|deep learning|\bnlp\b|computer vision|analytics|\bbi\b"),
    ("Mobile", r"mobile|android|\bios\b|flutter|react native|kotlin|swift"),
    ("Full Stack", r"full[\s-]?stack|mern|mean"),
    ("Frontend", r"front[\s-]?end|react|angular|\bvue\b|\bui\b developer|web developer"),
    ("Backend", r"back[\s-]?end|\.net|java\b|node|nestjs|django|spring|php|laravel|golang|\bapi\b"),
    ("Embedded / Hardware", r"embedded|firmware|hardware|fpga|electronics"),
    ("Product / Project", r"product|project manager|scrum|agile|program manager|business analyst"),
    ("Design", r"design|\bux\b|ui/ux"),
    ("Software Engineering (general)", r"software|developer|engineer|programmer|\bsde\b|\bswe\b"),
    ("Student", r"student|undergrad|graduate|fresh grad|teaching assistant|\bta\b"),
]

LEVELS = [
    ("Executive", r"\bceo\b|\bcto\b|\bcoo\b|\bcio\b|founder|co-founder|vice president|\bvp\b|chief|director|head of|managing partner"),
    ("Lead / Manager", r"\blead\b|manager|principal|staff|architect|team leader|tech lead"),
    ("Senior", r"senior|\bsr\.?\b|\biii\b|\bl6\b|\bsde\s?3\b"),
    ("Intern", r"intern|trainee|apprentice|summer"),
    ("Junior", r"junior|\bjr\.?\b|associate|entry|graduate|fresh|\bi\b$|\bl3\b|\bsde\s?1\b"),
    ("Mid", r"\bii\b|\bmid\b|\bl4\b|\bl5\b|\bsde\s?2\b"),
    ("Student", r"student|undergrad"),
]

DEPT_POINTS = {
    "Backend": 3, "Full Stack": 3, "Software Engineering (general)": 2, "Recruiting / HR": 3,
    "DevOps / Cloud / SRE": 2, "Data / AI / ML": 1, "Testing / QA": 1,
}
LEVEL_POINTS = {"Junior": 3, "Mid": 3, "Intern": 1, "Senior": 2, "Lead / Manager": 2, "Executive": 1}


def classify(text, rules, default):
    t = (text or "").lower()
    for label, pattern in rules:
        if re.search(pattern, t):
            return label
    return default


def target_of(company):
    c = (company or "").lower()
    for name, keys in TARGET_COMPANIES.items():
        if any(k in c for k in keys):
            return name
    return ""


def priority(row):
    p = 0
    if row["Target Company"]:
        p += 10
    if re.search(r"ain shams|fcis|\basu\b", (row["Company"] + " " + row["Position"]).lower()):
        p += 4
    p += DEPT_POINTS.get(row["Department"], 0)
    p += LEVEL_POINTS.get(row["Level"], 0)
    return p


# LinkedIn stays quiet during exams (from the playbook) and on Fri/Sat.
PAUSES = [(date(2027, 1, 2), date(2027, 1, 21)), (date(2027, 5, 25), date(2027, 6, 24))]


def is_work_day(d):
    if d.weekday() in (4, 5):  # Friday, Saturday
        return False
    return not any(a <= d <= b for a, b in PAUSES)


def next_work_day(d):
    while not is_work_day(d):
        d += timedelta(days=1)
    return d


def read_linkedin_export(path):
    # LinkedIn puts a few "Notes:" lines above the real header row.
    lines = Path(path).read_text(encoding="utf-8-sig").splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("First Name")), None)
    if start is None:
        sys.exit("Could not find the 'First Name,Last Name,...' header. Is this LinkedIn's Connections.csv?")
    return list(csv.DictReader(lines[start:]))


NOISE = re.compile(r"^(message|member.s name|member.s occupation|remove connection|more actions|"
                   r"more|follow|pending|\d+ connections?|sort by:.*|search with filters|manage synced.*)$", re.I)
CONNECTED = re.compile(r"^connected (?:on )?(.+)$", re.I)


def split_headline(headline):
    """'Senior Backend Engineer at Noon | NestJS' -> ('Senior Backend Engineer', 'Noon')"""
    h = re.split(r"\s[|•·]\s", headline)[0].strip()
    m = re.search(r"^(.*?)\s+(?:at|@)\s*(.+)$", h, re.I) or re.search(r"^(.*?)\s*@\s*(.+)$", h)
    if m:
        return m.group(1).strip(" -,"), re.split(r"\s[-–,]\s|,", m.group(2))[0].strip()
    return h, ""


def read_connections_page(path):
    """Parse text copied (Ctrl+A, Ctrl+C) from linkedin.com/mynetwork/invite-connect/connections/."""
    lines = [l.strip() for l in Path(path).read_text(encoding="utf-8-sig").splitlines()]
    lines = [l for l in lines if l and not NOISE.match(l)]
    people = []
    for i, line in enumerate(lines):
        m = CONNECTED.match(line)
        if not m or i < 2:
            continue
        headline, name = lines[i - 1], lines[i - 2]
        title, company = split_headline(headline)
        people.append({"First Name": name, "Last Name": "", "URL": "", "Email Address": "",
                       "Company": company, "Position": title, "Headline": headline,
                       "Connected On": m.group(1)})
    return people


def norm(name):
    return re.sub(r"[^\w]", "", name.lower())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("connections_csv", nargs="?", help="Connections.csv from LinkedIn's larger archive (names + URLs)")
    ap.add_argument("--page", help="Text file copied from your LinkedIn Connections page (headlines)")
    ap.add_argument("--start", default=(date.today() + timedelta(days=1)).isoformat(),
                    help="First outreach day, YYYY-MM-DD (default: tomorrow)")
    ap.add_argument("--per-day", type=int, default=5)
    args = ap.parse_args()

    if not args.connections_csv and not args.page:
        sys.exit("Give Connections.csv, --page connections_page.txt, or both.")
    page = read_connections_page(args.page) if args.page else []
    if args.connections_csv:
        raw = read_linkedin_export(args.connections_csv)
        by_name = {norm(p["First Name"]): p for p in page}
        matched = 0
        for r in raw:
            p = by_name.pop(norm(f"{r.get('First Name', '')}{r.get('Last Name', '')}"), None)
            if p:
                matched += 1
                if not r.get("Position"):
                    r["Position"], r["Company"], r["Headline"] = p["Position"], p["Company"], p["Headline"]
        raw += list(by_name.values())  # on the page but not in the archive
        if page:
            print(f"Matched {matched} archive rows to page headlines")
    else:
        raw = page
    rows = []
    for r in raw:
        position = r.get("Position", "").strip()
        company = r.get("Company", "").strip()
        row = {
            "Name": f"{r.get('First Name', '').strip()} {r.get('Last Name', '').strip()}".strip(),
            "Company": company,
            "Position": position,
            "Headline": r.get("Headline", position).strip(),
            "Department": classify(r.get("Headline") or position, DEPARTMENTS, "Other"),
            "Level": classify(position, LEVELS, "Mid" if position else "Unknown"),
            "Target Company": target_of(company),
            "Profile URL": r.get("URL", "").strip(),
            "Email": r.get("Email Address", "").strip(),
            "Connected On": r.get("Connected On", "").strip(),
        }
        row["Priority"] = priority(row)
        rows.append(row)

    rows.sort(key=lambda x: (-x["Priority"], x["Target Company"] == "", x["Company"].lower()))

    # 5 people per LinkedIn day; each gets Msg 1, then Follow-up 1 (+5d) and Follow-up 2 (+14d).
    day = next_work_day(datetime.strptime(args.start, "%Y-%m-%d").date())
    used = 0
    for i, row in enumerate(rows, 1):
        if used == args.per_day:
            day = next_work_day(day + timedelta(days=1))
            used = 0
        used += 1
        row["Batch #"] = (i - 1) // args.per_day + 1
        row["Msg 1 Date"] = day.isoformat()
        row["Msg 1 Day"] = day.strftime("%a")
        row["Follow-up 1 Date"] = next_work_day(day + timedelta(days=5)).isoformat()
        row["Follow-up 2 Date"] = next_work_day(day + timedelta(days=14)).isoformat()
        row.update({"Msg 1 Sent (Y/N)": "", "FU1 Sent (Y/N)": "", "FU2 Sent (Y/N)": "",
                    "Replied (Y/N)": "", "Call Date": "", "Referral Asked (Job ID)": "",
                    "Status": "Not contacted", "Notes": ""})

    cols = ["Batch #", "Msg 1 Date", "Msg 1 Day", "Priority", "Name", "Company", "Target Company",
            "Position", "Department", "Level", "Headline", "Profile URL", "Email", "Connected On",
            "Msg 1 Sent (Y/N)", "Follow-up 1 Date", "FU1 Sent (Y/N)", "Follow-up 2 Date", "FU2 Sent (Y/N)",
            "Replied (Y/N)", "Call Date", "Referral Asked (Job ID)", "Status", "Notes"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8-sig") as f:  # BOM so Excel shows Arabic names correctly
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    targets = sum(1 for r in rows if r["Target Company"])
    print(f"{len(rows)} connections -> {OUT}")
    print(f"{targets} at your 7 target companies (scheduled first)")
    print(f"Plan runs {rows[0]['Msg 1 Date']} to {rows[-1]['Msg 1 Date']} at {args.per_day}/day (Sun-Thu, exam pauses skipped)")


if __name__ == "__main__":
    main()
