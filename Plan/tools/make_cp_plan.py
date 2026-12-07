r"""
Road to ACPC, version 3 (5 Dec 2026). Everything starts on Sun 6 Dec 2026. Problem solving = 4 hours a day.

    python E:\Yosef\Plan\tools\import_junior_sheet.py "<Junior Training Sheet .xlsx>"   (once)
    python E:\Yosef\Plan\tools\make_cp_plan.py

A normal day (Sun-Thu):
  morning 2 h : 2 LeetCode problems (NeetCode 150 order, 60 min) + Junior Sheet (60 min)
  evening 2 h : topic of the day (video 30 min + 1 Codeforces problem on it, 30 min) + Junior Sheet (60 min)
  -> 5 level-A or 3 level-B sheet problems a day
Level 2 days (Sun/Tue/Thu from 1 Mar): 2 LeetCode + acmASCIS Level 2 topic (practice + sheet on vjudge), no sheet.
Saturday: Junior Sheet 2 h (4 A / 3 B) + a 2-hour virtual contest. No LeetCode. Friday off.
Exam days: 1 sheet problem. From 25 Jun: team contests Sat/Mon/Wed.
Edits E:\Yosef\Plan\app\data.json in place: days' cp entries, and day.p / day.lc (the LeetCode problems). Safe to re-run.
"""
import json
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import quote

DATA = Path(r"E:\Yosef\Plan\app\data.json")
SHEET = Path(r"E:\Yosef\Plan\junior_sheet.json")
CP_START = date(2026, 12, 7)
LIGHT_DAYS = {"2026-12-16", "2026-12-19"}  # all-day events: only the morning 2 h (2 LeetCode + 3 sheet)

# Real December, as Yosef described it on 6 Dec: projects instead of the planned finals prep until the practicals.
# mode CRUNCH = project blocks all day (the app keeps the 4 hours of problem solving around them).
DEC_OVERRIDES = {
    **{f"2026-12-{d:02d}": ("CRUNCH", "GAME PROJECT (solo, due 16 Dec): levels 0 and 1 with Yousef Hassan, no AI · due by 9 Dec") for d in (7, 8, 9)},
    **{f"2026-12-{d:02d}": ("CRUNCH", "GAME PROJECT (due 16 Dec): the remaining levels, then test and polish") for d in (10, 11, 12, 13, 14)},
    "2026-12-15": ("CRUNCH", "GAME PROJECT: final build, test, and submit tonight (due tomorrow; you're out all day)"),
    "2026-12-16": ("EVENT", "EVENT: GDG 6th October / ITIDA at Smart Village, 10 AM – 5 PM · game project due today"),
    "2026-12-17": ("CRUNCH", "NEXT PROJECT + lab revision for the practicals (start 19 Dec)"),
    "2026-12-18": ("CRUNCH", "Lab revision for the practicals (start 19 Dec) + next project"),
    "2026-12-19": ("EVENT", "EVENT: GDG at the Greek Campus, 10 AM – 5 PM · practicals start today: check your lab exam time first"),
}
L2_START = date(2027, 3, 1)
SUMMER_START = date(2027, 6, 25)
END = date(2027, 8, 31)
VJ = "https://vjudge.net/group/lvl2training2025mirror"
FULL = {"A": 5, "B": 3, "C1": 3}   # Sun-Thu: 2 h of sheet
HALF = {"A": 4, "B": 3, "C1": 2}   # Saturday: 2 h of sheet

# NeetCode 150, in NeetCode's order. (number, title, hard?, premium on LeetCode -> use the NeetCode free version)
NEETCODE = [
    ("Arrays & Hashing", [(217, "Contains Duplicate"), (242, "Valid Anagram"), (1, "Two Sum"), (49, "Group Anagrams"),
        (347, "Top K Frequent Elements"), (271, "Encode and Decode Strings", "P"), (238, "Product of Array Except Self"),
        (36, "Valid Sudoku"), (128, "Longest Consecutive Sequence")]),
    ("Two Pointers", [(125, "Valid Palindrome"), (167, "Two Sum II"), (15, "3Sum"), (11, "Container With Most Water"),
        (42, "Trapping Rain Water", "H")]),
    ("Sliding Window", [(121, "Best Time to Buy and Sell Stock"), (3, "Longest Substring Without Repeating Characters"),
        (424, "Longest Repeating Character Replacement"), (567, "Permutation in String"),
        (76, "Minimum Window Substring", "H"), (239, "Sliding Window Maximum", "H")]),
    ("Stack", [(20, "Valid Parentheses"), (155, "Min Stack"), (150, "Evaluate Reverse Polish Notation"),
        (22, "Generate Parentheses"), (739, "Daily Temperatures"), (853, "Car Fleet"), (84, "Largest Rectangle in Histogram", "H")]),
    ("Binary Search", [(704, "Binary Search"), (74, "Search a 2D Matrix"), (875, "Koko Eating Bananas"),
        (153, "Find Minimum in Rotated Sorted Array"), (33, "Search in Rotated Sorted Array"),
        (981, "Time Based Key-Value Store"), (4, "Median of Two Sorted Arrays", "H")]),
    ("Linked List", [(206, "Reverse Linked List"), (21, "Merge Two Sorted Lists"), (143, "Reorder List"),
        (19, "Remove Nth Node From End of List"), (138, "Copy List with Random Pointer"), (2, "Add Two Numbers"),
        (141, "Linked List Cycle"), (287, "Find the Duplicate Number"), (146, "LRU Cache"),
        (23, "Merge k Sorted Lists", "H"), (25, "Reverse Nodes in k-Group", "H")]),
    ("Trees", [(226, "Invert Binary Tree"), (104, "Maximum Depth of Binary Tree"), (543, "Diameter of Binary Tree"),
        (110, "Balanced Binary Tree"), (100, "Same Tree"), (572, "Subtree of Another Tree"),
        (235, "Lowest Common Ancestor of a BST"), (102, "Binary Tree Level Order Traversal"),
        (199, "Binary Tree Right Side View"), (1448, "Count Good Nodes in Binary Tree"), (98, "Validate Binary Search Tree"),
        (230, "Kth Smallest Element in a BST"), (105, "Construct Binary Tree from Preorder and Inorder"),
        (124, "Binary Tree Maximum Path Sum", "H"), (297, "Serialize and Deserialize Binary Tree", "H")]),
    ("Tries", [(208, "Implement Trie"), (211, "Design Add and Search Words"), (212, "Word Search II", "H")]),
    ("Heap / Priority Queue", [(703, "Kth Largest Element in a Stream"), (1046, "Last Stone Weight"),
        (973, "K Closest Points to Origin"), (215, "Kth Largest Element in an Array"), (621, "Task Scheduler"),
        (355, "Design Twitter"), (295, "Find Median from Data Stream", "H")]),
    ("Backtracking", [(78, "Subsets"), (39, "Combination Sum"), (46, "Permutations"), (90, "Subsets II"),
        (40, "Combination Sum II"), (79, "Word Search"), (131, "Palindrome Partitioning"),
        (17, "Letter Combinations of a Phone Number"), (51, "N-Queens", "H")]),
    ("Graphs", [(200, "Number of Islands"), (133, "Clone Graph"), (695, "Max Area of Island"),
        (417, "Pacific Atlantic Water Flow"), (130, "Surrounded Regions"), (994, "Rotting Oranges"),
        (286, "Walls and Gates", "P"), (207, "Course Schedule"), (210, "Course Schedule II"), (684, "Redundant Connection"),
        (323, "Number of Connected Components", "P"), (261, "Graph Valid Tree", "P"), (127, "Word Ladder", "H")]),
    ("Advanced Graphs", [(332, "Reconstruct Itinerary", "H"), (1584, "Min Cost to Connect All Points"),
        (743, "Network Delay Time"), (778, "Swim in Rising Water", "H"), (269, "Alien Dictionary", "HP"),
        (787, "Cheapest Flights Within K Stops")]),
    ("1-D DP", [(70, "Climbing Stairs"), (746, "Min Cost Climbing Stairs"), (198, "House Robber"), (213, "House Robber II"),
        (5, "Longest Palindromic Substring"), (647, "Palindromic Substrings"), (91, "Decode Ways"), (322, "Coin Change"),
        (152, "Maximum Product Subarray"), (139, "Word Break"), (300, "Longest Increasing Subsequence"),
        (416, "Partition Equal Subset Sum")]),
    ("2-D DP", [(62, "Unique Paths"), (1143, "Longest Common Subsequence"), (309, "Best Time to Buy and Sell Stock with Cooldown"),
        (518, "Coin Change II"), (494, "Target Sum"), (97, "Interleaving String"),
        (329, "Longest Increasing Path in a Matrix", "H"), (115, "Distinct Subsequences", "H"), (72, "Edit Distance"),
        (312, "Burst Balloons", "H"), (10, "Regular Expression Matching", "H")]),
    ("Greedy", [(53, "Maximum Subarray"), (55, "Jump Game"), (45, "Jump Game II"), (134, "Gas Station"),
        (846, "Hand of Straights"), (1899, "Merge Triplets to Form Target Triplet"), (763, "Partition Labels"),
        (678, "Valid Parenthesis String")]),
    ("Intervals", [(57, "Insert Interval"), (56, "Merge Intervals"), (435, "Non-overlapping Intervals"),
        (252, "Meeting Rooms", "P"), (253, "Meeting Rooms II", "P"), (1851, "Minimum Interval to Include Each Query", "H")]),
    ("Math & Geometry", [(48, "Rotate Image"), (54, "Spiral Matrix"), (73, "Set Matrix Zeroes"), (202, "Happy Number"),
        (66, "Plus One"), (50, "Pow(x, n)"), (43, "Multiply Strings"), (2013, "Detect Squares")]),
    ("Bit Manipulation", [(136, "Single Number"), (191, "Number of 1 Bits"), (338, "Counting Bits"), (190, "Reverse Bits"),
        (268, "Missing Number"), (371, "Sum of Two Integers"), (7, "Reverse Integer")]),
]


def yt(q):
    return "https://www.youtube.com/results?search_query=" + quote(q)


def cf(tag, lo, hi):
    return f"https://codeforces.com/problemset?order=BY_SOLVED_DESC&tags={quote(tag)},{lo}-{hi}"


# Topic of the day: (name, days, Codeforces tag, rating range, video search words)
TOPICS = [
    ("C++ and the STL for contests", 3, "implementation", (800, 1000), "C++ STL competitive programming"),
    ("Complexity: what passes in 1 second", 1, "brute force", (800, 1000), "time complexity competitive programming"),
    ("Implementation and simulation", 2, "implementation", (800, 1100), "implementation problems codeforces"),
    ("Math basics: parity, divisibility, formulas", 3, "math", (800, 1200), "math for competitive programming"),
    ("Strings", 2, "strings", (800, 1200), "strings competitive programming"),
    ("Sorting and greedy", 4, "greedy", (1000, 1300), "greedy algorithms competitive programming"),
    ("Prefix sums and difference arrays", 2, "implementation", (1000, 1300), "prefix sum difference array"),
    ("Binary search (and on the answer)", 4, "binary search", (1100, 1400), "binary search on answer"),
    ("Two pointers and sliding window", 3, "two pointers", (1100, 1400), "two pointers technique"),
    ("Number theory: primes, sieve, gcd, modular arithmetic", 4, "number theory", (1100, 1500), "number theory sieve gcd modular"),
    ("Bitmasks", 2, "bitmasks", (1100, 1400), "bit manipulation competitive programming"),
    ("Constructive algorithms", 2, "constructive algorithms", (1100, 1500), "constructive algorithms codeforces"),
    ("Recursion and backtracking", 3, "brute force", (1100, 1400), "recursion backtracking competitive programming"),
    ("Graphs: BFS and DFS", 4, "dfs and similar", (1200, 1500), "BFS DFS graphs competitive programming"),
    ("DP intro", 4, "dp", (1100, 1400), "dynamic programming for beginners"),
    # after Level 2 starts these run on Mon/Wed and in the summer
    ("Shortest paths: Dijkstra", 3, "shortest paths", (1300, 1700), "dijkstra competitive programming"),
    ("Disjoint set union (DSU)", 2, "dsu", (1300, 1700), "disjoint set union"),
    ("Trees: DFS on trees, subtree sizes, LCA idea", 3, "trees", (1300, 1700), "trees competitive programming"),
    ("Segment tree", 4, "data structures", (1500, 1800), "segment tree"),
    ("String hashing and KMP", 3, "hashing", (1400, 1800), "string hashing KMP"),
    ("Combinatorics", 2, "combinatorics", (1400, 1800), "combinatorics competitive programming"),
    ("Games", 2, "games", (1300, 1700), "game theory competitive programming"),
    ("Advanced DP: bitmask and digit DP", 4, "dp", (1600, 1900), "bitmask dp digit dp"),
]

L2_TOPICS = [
    ("Recursion and backtracking", "Practice #1, Sheet #1, Contest #1"),
    ("Number theory", "Practice #2, Sheet #2, Contest #2"),
    ("Graph I", "Practice #3, Sheet #3, Contest #3"),
    ("Graph II", "Practice #4, Sheet #4, Contest #4"),
    ("Iterative DP", "Practice #5, Sheet #5, Contest #5"),
    ("Recursive DP", "Practice #6, Sheet #6, Contest #6"),
    ("Combinatorics and probability", "Practice #7, Sheet #7"),
]
L2_DAYS_PER_TOPIC = 5

EVENTS = {
    "2026-12-07": "Day 1. Set up: Codeforces, vjudge and LeetCode accounts, a C++ template, and a GitHub repo for your solutions (push every solved problem, that keeps GitHub green too). Message the acmASCIS coach: are you eligible for the 2027 ICPC season if you graduate in June 2027, when does Level 2 start, how are ECPC teams formed? (eligibility@icpc.global if unsure)",
    "2026-12-09": "Deadline: game levels 0 and 1 done with Yousef Hassan, without AI.",
    "2026-12-15": "Submit the game project tonight: tomorrow you're at the Smart Village event all day.",
    "2026-12-16": "Event day: GDG 6th October / ITIDA at Smart Village, 10 AM – 5 PM. Take your CV and LinkedIn QR code, talk to 3 people, and connect with them on LinkedIn tonight.",
    "2026-12-19": "Event day: GDG at the Greek Campus, 10 AM – 5 PM. Your practicals start today: if a lab exam is today, it comes first.",
    "2026-12-31": "Check: NeetCode Arrays → Stack done, sheet level A around 90/206.",
    "2027-01-22": "Exams are over: back to the full 4 hours.",
    "2027-03-01": "Level 2 starts (last season it began on 9 March): join the acmASCIS Level 2 group on vjudge and follow its practice, sheet and contest each week.",
    "2027-04-29": "Milestone: Specialist on Codeforces (1400) and your team of 3 decided.",
    "2027-06-25": "Summer team training starts: a full team contest 3 times a week (Sat, Mon, Wed).",
    "2027-07-29": "Milestone: 1600 on Codeforces, and the team solves 5+ problems in a past ECPC set.",
    "2027-08-15": "ECPC qualifications (around mid to late August, as last season). Confirm the date on icpc.global and register the team with your coach.",
}


def fix_url(u):
    u = u.strip()
    if not u.startswith("http"):
        u = "https://" + u
    return u.replace("http://", "https://")


def main():
    D = json.loads(DATA.read_text(encoding="utf-8"))
    days = D["days"]
    for d in days:
        if d["d"] in DEC_OVERRIDES:
            d["m"], d["f"] = DEC_OVERRIDES[d["d"]]
    last, qp = date.fromisoformat(days[-1]["d"]), days[-1]["qp"]
    while last < END:
        last += timedelta(days=1)
        qp += 1
        days.append({"d": last.isoformat(), "m": "ACPC SUMMER", "p": "", "lc": [],
                     "f": "Mornings: applications, interviews, Dentafolio · Afternoons: team training for ECPC",
                     "t": None, "tx": "Tech reading is finished. Review your notes.", "n": None, "nx": "", "qp": qp})

    sheet = [dict(p, u=fix_url(p["u"]), v=fix_url(p["v"]) if p["v"] else "")
             for p in json.loads(SHEET.read_text(encoding="utf-8")) if p["lvl"] in FULL]
    for p in sheet:
        p.pop("d", None)
    spos = 0

    def take_sheet(quota):
        nonlocal spos
        out = []
        while spos < len(sheet):
            lim = quota if isinstance(quota, int) else quota[sheet[spos]["lvl"]]
            if len(out) >= lim:
                break
            out.append(sheet[spos])
            spos += 1
        return out

    lc_queue = [(cat, p[0], p[1], len(p) > 2 and "H" in p[2], len(p) > 2 and "P" in p[2]) for cat, ps in NEETCODE for p in ps]
    lpos = 0

    def take_lc():
        nonlocal lpos
        out, load = [], 0
        while lpos < len(lc_queue) and load < 2:
            item = lc_queue[lpos]
            cost = 2 if item[3] else 1
            if out and load + cost > 2:
                break
            out.append(item)
            load += cost
            lpos += 1
        return out

    topics = [(t, i) for t in TOPICS for i in range(t[1])]
    tpos = 0

    def take_topic():
        nonlocal tpos
        if tpos >= len(topics):
            return {"name": "Mixed practice: your weakest topic", "part": "", "cf": cf("", 1400, 1900).replace("tags=%2C", "tags="),
                    "lo": 1400, "hi": 1900, "vid": [["How to practice", yt("codeforces how to practice upsolving")]]}
        (name, n, tag, (lo, hi), vq), i = topics[tpos]
        tpos += 1
        return {"name": name, "part": f"{i + 1}/{n}", "cf": cf(tag, lo, hi), "lo": lo, "hi": hi,
                "vid": [["Arabic: Mostafa Saad", yt("Mostafa Saad Ibrahim " + vq)], ["English", yt(vq)]]}

    l2_slots = [(t, i) for t in L2_TOPICS for i in range(L2_DAYS_PER_TOPIC)]
    l2i, l2_topic = 0, None
    phases = {}

    def phase(key, label, cur):
        ph = phases.setdefault(key, {"topic": label, "from": cur, "to": cur})
        ph["to"] = cur

    for d in days:
        cur = d["d"]
        iso = date.fromisoformat(cur)
        w = (iso.weekday() + 1) % 7  # 0 = Sunday
        mode = d["m"]
        d.pop("cp", None)
        if iso < CP_START:
            if cur >= "2026-12-02":
                d["p"], d["lc"] = "Not planned: the plan starts on Mon 7 Dec", []
            continue
        cp, sheet_quota, lc = None, 0, False
        if mode in ("FINALS 1", "FINALS 2"):
            if w != 5:
                cp, sheet_quota = {"k": "sheet", "min": True}, 1
        elif w == 5 or mode == "RESET":
            cp = None
        elif iso >= SUMMER_START and w in (6, 1, 3):
            cp = {"k": "team"}
        elif w == 6 and cur not in LIGHT_DAYS:
            cp = {"k": "l2c", "topic": l2_topic[0], "sets": l2_topic[1]} if iso >= L2_START and l2_topic else {"k": "vc"}
            sheet_quota = HALF
        elif iso >= L2_START and iso < SUMMER_START and w in (0, 2, 4) and l2i < len(l2_slots):
            (topic, sets), i = l2_slots[l2i]
            l2i += 1
            l2_topic = (topic, sets)
            cp, lc = {"k": "l2", "topic": topic, "part": f"{i + 1}/{L2_DAYS_PER_TOPIC}", "sets": sets}, True
            phase("L2 " + topic, "Level 2 · " + topic, cur)
        elif cur in LIGHT_DAYS:  # all-day event: morning block only
            cp, sheet_quota, lc = {"k": "sheet", "light": True}, 3, True
        else:
            cp, sheet_quota, lc = {"k": "sheet", "eve": True}, FULL, True
            cp["topic"] = take_topic()
            phase("T " + cp["topic"]["name"], "Topic · " + cp["topic"]["name"], cur)
        if sheet_quota:
            probs = take_sheet(sheet_quota)
            for p in probs:
                p["d"] = cur
                phase("Sheet " + p["lvl"], f"Junior Sheet level {p['lvl']}", cur)
            cp["n"] = len(probs)
        if lc:
            items = take_lc()
            if items:
                d["p"] = " · ".join(f"LC {n} {t}{' (hard)' if h else ''}{'*' if pr else ''}" for _, n, t, h, pr in items) + f"  ({items[0][0]})"
                d["lc"] = [str(n) for _, n, *_ in items]
                for it in items:
                    phase("LC", "LeetCode · NeetCode 150", cur)
            else:
                d["p"], d["lc"] = "LeetCode: re-solve 2 problems you needed help with", []
        elif cp and cp["k"] in ("vc", "l2c"):
            d["p"], d["lc"] = "No LeetCode today: Saturday is sheet + contest", []
        elif cp and cp.get("min"):
            d["p"], d["lc"] = "Exam day: no LeetCode. 1 sheet problem at most.", []
        elif cp and cp["k"] == "team":
            d["p"], d["lc"] = "Team contest day: no LeetCode", []
        elif not cp:
            d["p"], d["lc"] = "Rest day: no problem solving", []
        if cur in EVENTS:
            cp = dict(cp or {"k": "off"}, ev=EVENTS[cur])
        if cp:
            d["cp"] = cp

    D["cp"] = {
        "goal": "Qualify from ECPC 2027 to ACPC 2027 with a team of 3",
        "sheet": [{k: p[k] for k in ("id", "lvl", "n", "u", "v", "note", "d") if p.get(k)} for p in sheet],
        "phases": sorted(phases.values(), key=lambda p: p["from"]),
        "events": [{"d": k, "t": v} for k, v in sorted(EVENTS.items())],
        "links": [
            ["NeetCode 150 (videos + free versions of the starred premium problems)", "https://neetcode.io/practice"],
            ["acmASCIS Level 2 Training (vjudge mirror)", VJ],
            ["Junior Training Sheet by Dr. Mostafa Saad", "https://goo.gl/unDETI"],
            ["Codeforces contests (live and virtual)", "https://codeforces.com/contests"],
            ["Codeforces EDU: binary search, two pointers, DSU, segment tree", "https://codeforces.com/edu/courses"],
            ["Codeforces Gym: past ECPC / ACPC sets", "https://codeforces.com/gyms"],
            ["CSES problem set", "https://cses.fi/problemset/"],
            ["ICPC regional finder: ECPC dates", "https://icpc.global/regionals/finder/ECPC"],
        ],
    }
    DATA.write_text(json.dumps(D, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    by = {}
    for p in sheet:
        if p.get("d"):
            by.setdefault(p["lvl"], [p["d"], p["d"]])[1] = p["d"]
    print("sheet:", {k: f"{v[0]} -> {v[1]}" for k, v in by.items()}, "| unscheduled", sum(1 for p in sheet if not p.get("d")))
    print("LeetCode: NeetCode 150 done by", phases.get("LC", {}).get("to"), f"({lpos}/{len(lc_queue)})")
    print("topics used:", tpos, "of", len(topics), "| Level 2 days:", l2i)


if __name__ == "__main__":
    main()
