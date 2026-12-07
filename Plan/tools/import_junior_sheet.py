r"""
Read Dr. Mostafa Saad's Junior Training Sheet (xlsx) into a JSON list the planner can schedule.

    python E:\Yosef\Plan\tools\import_junior_sheet.py "C:\Users\Yousef\Downloads\Junior Training Sheet V7.0 - ___READ row 34 to make your own EDITABLE COPY___.xlsx"

Writes E:\Yosef\Plan\junior_sheet.json: [{"id": "A-1", "lvl": "A", "n": name, "u": problem link, "v": video link or "", "note": text}]
A row that holds only a video or a note ("Study STL") is attached to the next problem as something to do first.
"""
import json
import re
import sys
from pathlib import Path

import openpyxl

OUT = Path(r"E:\Yosef\Plan\junior_sheet.json")
LEVELS = ["A", "B", "C1", "C2", "D1", "D2", "D3"]
HL = re.compile(r'HYPERLINK\(\s*"([^"]+)"\s*(?:[,;]\s*"([^"]*)")?', re.I)


def links(row):
    out = []
    for v in row:
        for m in HL.finditer(str(v or "")):
            out.append((m.group(1), m.group(2) or ""))
    return out


def main(path):
    wb = openpyxl.load_workbook(path)
    items = []
    for lvl in LEVELS:
        ws = wb[lvl]
        pending_v, pending_note, k = "", "", 0
        for row in ws.iter_rows(min_row=3, values_only=True):
            ls = links(row)
            vids = [u for u, _ in ls if "youtube" in u or "youtu.be" in u]
            probs = [(u, t) for u, t in ls if u not in vids]
            texts = [str(v).strip() for v in row if isinstance(v, str) and v.strip() and not v.startswith("=")]
            if not probs:
                if vids:
                    pending_v = vids[0]
                if texts and not texts[0].startswith(("AC Averages", "Sample", "DON'T", "Remove the given")):
                    pending_note = texts[0][:120]
                continue
            u, label = probs[0]
            name = row[0] if isinstance(row[0], str) and not row[0].startswith("=") else (label or u.rstrip("/").split("/")[-1])
            k += 1
            items.append({"id": f"{lvl}-{k}", "lvl": lvl, "n": str(name).strip()[:90], "u": u,
                          "v": vids[0] if vids else pending_v, "note": pending_note})
            pending_v, pending_note = "", ""
    OUT.write_text(json.dumps(items, ensure_ascii=False, indent=0), encoding="utf-8")
    from collections import Counter
    print(len(items), "problems:", dict(Counter(i["lvl"] for i in items)), "| with a video:", sum(1 for i in items if i["v"]))
    for i in items[:5] + [x for x in items if x["lvl"] == "B"][:3]:
        print(" ", i)


if __name__ == "__main__":
    main(sys.argv[1])
