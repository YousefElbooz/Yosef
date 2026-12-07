r"""
Night reading, version 2 (2 Dec 2026): Yosef's own books first, habit books removed.

    python E:\Yosef\Plan\tools\update_night_reading.py

- Removes Atomic Habits and Deep Work.
- Adds the books he is reading now (bought from Dar Dawen): Qahwa Sabahiya Ma'a Al-Nafs, The Procrastination Cure,
  Think Less Do More, Polymath. Their chapter lists weren't findable, so sessions go by ~25 pages
  ("start where you stopped") with reflection questions about applying the reading, not about specific chapter content.
- Re-numbers every night-reading slot in app/data.json from the first one.
"""
import json
from pathlib import Path

DATA = Path(r"E:\Yosef\Plan\app\data.json")
REMOVE = {"AH", "DW"}

# قهوة صباحية مع النفس: PDF pages per night (135-page PDF), and the book's own exercises in that range,
# summarised (not copied) with their PDF page so he answers them from the book itself.
QSN_PARTS = [
    (3, 13, "المقدمة + الرشفة الأولى: السعادة (1)", [
        "ص 4: إزاي تقرأ الكتاب و«العهد»: الكتاب عايزك تمسك قلم وتجاوب بصدق.",
        "ص 6: السؤال اللي الكاتبة بتطلب تجاوب عليه بالقلم قبل ما تكمل.",
        "ص 9: اكتب لحظات السعادة اللي عدت عليك بالترقيم، وكل يوم قبل النوم اكتب لحظتين سعادة.",
        "ص 12: اكتب الفكرة اللي في الصفحة وفكر فيها.",
    ]),
    (14, 23, "الرشفة الأولى: السعادة (2)", [
        "ص 14: دفتر الامتنان: اكتب الحاجات اللي انت ممتن ليها في اي وقت من اليوم.",
        "ص 16: اكتب رسالة حب لنفسك.",
        "ص 17: اكتب اسماء ناس ناجحة في مجالك واللي قدموه.",
        "ص 18: اكتب اسم 3 اشخاص عايز تشكرهم وسبب الشكر.",
        "ص 21–22: جاوب على اسئلة الصفحة، واكتب اشكال العطاء اللي تقدر تقدمها.",
    ]),
    (24, 35, "الرشفة الثانية: الهدف (1)", [
        "ص 25: جاوب على الاسئلة بنعم او لا مع سبب كل اجابة.",
        "ص 26: النقاط اللي تحطها في اعتبارك وانت بتجاوب.",
        "ص 30: هل هدفك SMART؟",
        "ص 33: الاختبار الشخصي في الصفحة.",
    ]),
    (36, 46, "الرشفة الثانية: الهدف (2)", [
        "ص 36: اكتب اهدافك وقسمها لخطط يومية واسبوعية وشهرية.",
        "ص 37: اكتب هدف واحد وتخيل لحظة تحقيقه بكل التفاصيل.",
        "ص 39–41: سؤال قيمة الوقت، والاسئلة عن ازاي بتستغل وقتك.",
        "ص 46: هل الطبع ممكن يتغير؟",
    ]),
    (47, 58, "الرشفة الثانية: الهدف (3)", [
        "ص 47–48: اكتب هدفك الاول للـ 3 سنين الجاية واختبره بالاسئلة التسعة، وحط تاريخ بداية ونهاية.",
        "ص 54–55: اختار (أ) او (ب) في كل سؤال.",
    ]),
    (59, 70, "الرشفة الثانية: الهدف (4): التركيز والخوف من الفشل", [
        "ص 60–61: تمرين التركيز: غمض عينيك ثواني وبعدين جاوب على الاسئلة.",
        "ص 62: خصص وقت كل يوم للتركيز في خبر واحد، واكتب الحلول على ورق.",
        "ص 63: الاسئلة اللي في الصفحة.",
        "ص 66–67: هل الفشل كفكرة بيخوفك؟ جاوب على الاسئلة.",
    ]),
    (71, 85, "الرشفة الثالثة: الشغف", [
        "ص 78: دور على حد شغفه وصله للنجاح واكتب عنه 5 سطور.",
        "ص 81: اقعد لوحدك في مكان هادي وجاوب على الاسئلة، واسأل 3 اشخاص قريبين منك السؤال اللي في الصفحة.",
    ]),
    (86, 93, "الرشفة الرابعة: الثقة بالنفس (1)", [
        "ص 87: السؤال اللي الكاتبة عايزة اجابته مكتوبة بعد ما تفكر كويس.",
        "ص 88–89: جاوب على الاسئلة، والكاتبة بتشرح بعدها هدفها منها.",
        "ص 91: الاسئلة اللي بتجاوب عليها لوحدك وبصدق.",
    ]),
    (94, 100, "الرشفة الرابعة: الثقة بالنفس (2)", [
        "ص 94: ازاي تبدأ كلام مع حد متعرفوش.",
        "ص 98: كلم نفسك عن نفسك بكلمات ايجابية.",
        "ص 100: بطل المقارنة: قارن نفسك بنفسك بس.",
    ]),
    (101, 114, "الرشفة الخامسة: مواجهة غول الخوف", [
        "ص 107–108: تقنية الصورة التحفيزية وقاعدة الخمس ثواني.",
        "ص 110–111: واجه مخاوفك بالكتابة: جاوب على الاسئلة، واكتب خطة مكتوبة للتخلص منها ولو خطوات صغيرة.",
    ]),
    (115, 124, "الرشفة السادسة: تجاوز المحن والأزمات (1)", [
        "ص 115: الاسئلة عن اخر محنة مريت بيها: زودتك قوة ولا لأ؟",
        "ص 121: لو حياتك كتاب وانت المؤلف، كنت عايز قصتك تكمل ازاي؟",
    ]),
    (125, 135, "الرشفة السادسة: تجاوز المحن والأزمات (2) + أخيرًا", [
        "ص 125–126: اقتراح الكاتبة عشان تعرف ربنا اكتر من خلال اسمائه وصفاته.",
        "ص 135: الخاتمة.",
    ]),
]

NEW = [
    ("QSN", "قهوة صباحية مع النفس (د. نشوى صلاح، دار دون)", 12, [
        "ايه الفكرة اللي وقفت عندها في قراية النهارده، وليه؟",
        "ايه اللي قلقك النهارده؟ ايه منه في ايدك تعمله، وايه مش في ايدك؟",
        "اكتب شعور واحد حسيته النهارده، سميه باسمه، وايه اللي سببه.",
        "ايه حاجة واحدة هتعملها لنفسك بكره الصبح قبل ما تمسك الموبايل؟",
        "لو صاحبك بيمر باللي انت بتمر بيه دلوقتي، كنت هتقوله ايه؟",
        "ايه حاجة واحدة انت شاكر عليها النهارده؟",
    ]),
    ("PC", "The Procrastination Cure", 8, [
        "Which task did you put off today, and what feeling were you avoiding (boredom, fear of failing, not knowing where to start)?",
        "Pick one idea from tonight's pages. How exactly will you use it on tomorrow's first task?",
        "What's the smallest first step (under 5 minutes) for the task you're avoiding most?",
        "Which kind of procrastination in tonight's pages sounds most like you? Give a real example from this week.",
        "What did procrastinating cost you this week (time, marks, sleep, money)?",
        "What will you change in your room or on your phone tomorrow to make starting easier?",
    ]),
    ("TLDM", "Think Less, Do More (Peter Hollins)", 8, [
        "Which decision have you been overthinking? Write the next action, not the perfect answer.",
        "Where did you wait for motivation today instead of starting?",
        "Write tonight's main idea in one sentence, then one action you'll take on it within 24 hours.",
        "What does 'good enough' look like for the task in front of you this week?",
        "Which worry from today was about something you can't control?",
        "What did you start today without feeling ready? How did it go?",
    ]),
    ("PM", "Polymath (Peter Hollins)", 8, [
        "Which two of your skills could stack into something rarer (for example backend + problem solving + teaching)?",
        "Write tonight's main idea in one sentence, in your own words.",
        "How do you learn best: reading, building, or teaching? Plan one topic this week that way.",
        "How does tonight's reading change how you split your time between Codeforces, backend and university?",
        "Which skill are you collecting without going deep? Is that a problem right now?",
        "What's one field outside CS you're curious about, and a 20-minute way to start on it?",
    ]),
]


def main():
    D = json.loads(DATA.read_text(encoding="utf-8"))
    mine = {b for b, *_ in NEW}
    old = [s for s in D["nt"] if s["b"] not in REMOVE | mine]  # re-runs replace the new books, not duplicate them
    books = {k: v for k, v in D["booksNt"].items() if k not in REMOVE}
    new_sessions = []
    for key, title, parts, bank in NEW:
        books[key] = title
        if key == "QSN":  # real PDF page ranges, split at the book's chapters ("رشفات")
            for i, (lo, hi, chap, ex) in enumerate(QSN_PARTS):
                q = [bank[(i * 3 + j) % len(bank)] for j in range(3)]
                new_sessions.append({"b": key, "p": f"{chap} · صفحات {lo}–{hi} في ملف ال PDF", "pg": f"pp {lo}–{hi}",
                                     "q": q, "bq": ex, "pages": [lo, hi]})
            continue
        for i in range(parts):
            q = [bank[(i * 3 + j) % len(bank)] for j in range(3)]
            new_sessions.append({"b": key, "p": f"Part {i + 1} of {parts} (about 25 pages, start where you stopped)", "pg": "~25 pp", "q": q})
    D["nt"] = new_sessions + old
    D["booksNt"] = {k: books[k] for k in [b for b, *_ in NEW] + [k for k in books if k not in {b for b, *_ in NEW}]}
    import sys
    start = sys.argv[1] if len(sys.argv) > 1 else "0000"  # optional: first night (YYYY-MM-DD); earlier nights get no reading
    for d in D["days"]:
        if d["d"] < start:
            d["n"] = None
    slots = [d for d in D["days"] if d.get("n") is not None]
    for i, d in enumerate(slots):
        d["n"] = i if i < len(D["nt"]) else None
    DATA.write_text(json.dumps(D, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    left = D["nt"][len(slots):]
    print(f"{len(D['nt'])} sessions for {len(slots)} nights ({slots[0]['d']} -> {slots[-1]['d']})")
    order = []
    for s in D["nt"][:len(slots)]:
        if s["b"] not in order:
            order.append(s["b"])
    print("order:", " -> ".join(order))
    print("don't fit:", [(D["booksNt"][s["b"]], s["p"]) for s in left])


if __name__ == "__main__":
    main()
