r"""
Build a LinkedIn engagement plan from your saved Connections page.

1. On linkedin.com/mynetwork/invite-connect/connections/ click "Load more" until you have the people you want.
2. Ctrl+S -> "Webpage, Complete" -> save to Downloads.
3. python E:\Yosef\Plan\tools\build_engagement_plan.py "C:\Users\Yousef\Downloads\Connections _ LinkedIn.html"

Output:
  E:\Yosef\Plan\LinkedIn_Engagement_Plan.csv  - non-students worth contacting, 5/day, personalized messages
  E:\Yosef\Plan\LinkedIn_Skipped.csv          - students and non-tech profiles, with the reason

Re-running is safe: rows already in the plan keep their dates and everything you typed
(Sent / Replied / Notes...). New people are scheduled after the last planned day.
"""
import argparse
import csv
import json
import html
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from enrich_connections import DEPARTMENTS, LEVELS, classify, next_work_day  # noqa: E402

PLAN = Path(r"E:\Yosef\Plan\LinkedIn_Engagement_Plan.csv")
SKIPPED = Path(r"E:\Yosef\Plan\LinkedIn_Skipped.csv")
ALL = Path(r"E:\Yosef\Plan\LinkedIn_All_Connections.csv")
_OV = Path(r"E:\Yosef\Plan\message_overrides.json")
OVERRIDES = {k: v for k, v in json.loads(_OV.read_text(encoding="utf-8")).items() if not k.startswith("_")} if _OV.exists() else {}

TARGETS = {
    "Noon": r"\bnoon\b", "Siemens": r"siemens", "_VOIS": r"_?vois\b|vodafone",
    "Ejada": r"ejada", "Amazon": r"amazon|\baws\b", "Google": r"google(?! developer)", "Microsoft": r"microsoft",
}

STUDENT = re.compile(
    r"\bstudent\b|undergrad|freshman|sophomore|studying at|studium|"
    r"\b(senior|junior|sophomore|\d(st|nd|rd|th)[- ]year)\s+(cs|cse|is|it|ce|computer|systems|dual|electr|mechatr|civil|ai|data)"
    r"[^|]{0,40}(student|@|university|\bat\b)|"
    r"\b(cs|cse|is|ce|ai)\s*(\+\s*ai\s*)?@\s*\w+|fcai-cu\s*[’']\d\d|cs major|aast\s*[’']\d\d", re.I)
WORKING = re.compile(r"engineer|developer|scientist|sde|swe\b|architect", re.I)
NOT_JOB = re.compile(r"intern|trainee|resident|student|aspiring|ambassador|tutor|head|member|representative", re.I)
STILL_WORKS_STUDENT_OK = re.compile(r"master|msc|m\.sc|postgrad|phd|diploma", re.I)

TECH = re.compile(
    r"engineer|developer|software|swe|sde|devops|sre|cloud|backend|back-end|back end|frontend|front-end|"
    r"full[- ]?stack|qa\b|test|quality control|data|machine learning|\bai\b|\bml\b|architect|cto|tech lead|"
    r"programmer|\.net|java|flutter|android|ios|security|soc\b|cyber|product|it\b|integration|servicenow|"
    r"salesforce|development|project lead|infosec|grc|icpc|ecpc|codeforces|postgres|computer vision|"
    r"it administrator|application support|recruit|talent|\bhr\b|human resource|people|headhunt|founder|ceo|director|head of", re.I)

SEG = re.compile(r"\s*(?:\|\||\||•|·|✦|\sl\s|,(?=\s*[A-Z][a-z]+ )|\s-\s)\s*")
AT = re.compile(r"^(?P<title>.*?)\s*(?:\bat\b|@)\s*(?P<co>[^|•·,()]+)", re.I)


def parse_cards(path):
    s = Path(path).read_text(encoding="utf-8", errors="ignore")
    cards = re.split(r'componentkey="ConnectionCard_\d+-', s)[1:]
    out = []
    for c in cards:
        url = re.search(r'href="(https://www\.linkedin\.com/in/[^"]+)"', c)
        ps = re.findall(r"<p[^>]*>(.*?)</p>", c, re.S)
        conn = next((p for p in ps if p.startswith("Connected on")), "")
        name = html.unescape(re.sub(r"<[^>]+>", "", ps[0])).strip() if ps else ""
        head = re.search(r"<span>(.*?)</span>", c, re.S)
        headline = html.unescape(re.sub(r"<[^>]+>", "", head.group(1))).strip() if head else ""
        if url and name:
            out.append({"Name": name, "Profile URL": url.group(1), "Headline": headline,
                        "Connected On": conn.replace("Connected on ", "")})
    return out


def parse_csv(path):
    """CSV with name, profileUrl, headline, connectedOn, messageUrl (from the console export)."""
    with open(path, encoding="utf-8-sig") as f:
        return [{"Name": r["name"].strip(), "Profile URL": r["profileUrl"].strip(),
                 "Headline": r["headline"].strip(), "Message URL": r.get("messageUrl", "").strip(),
                 "Connected On": r["connectedOn"].replace("Connected on ", "").strip()}
                for r in csv.DictReader(f) if r.get("profileUrl")]


def norm_url(u):
    return (u or "").strip().split("?")[0].rstrip("/").replace("http://", "https://").lower()


def message_history(folder):
    """Per connection: how many messages each way, the last date, who wrote last, and the thread link."""
    path = Path(folder) / "messages.csv"
    if not path.exists():
        return {}
    with path.open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    from collections import Counter
    senders = Counter(norm_url(r["SENDER PROFILE URL"]) for r in rows if r["SENDER PROFILE URL"])
    if not senders:
        return {}
    me = senders.most_common(1)[0][0]
    hist = {}
    for r in sorted(rows, key=lambda r: r["DATE"]):
        snd = norm_url(r["SENDER PROFILE URL"])
        others = {norm_url(u) for u in r["RECIPIENT PROFILE URLS"].split(",")} | {snd}
        for o in others - {me, ""}:
            x = hist.setdefault(o, {"Msgs From Me": 0, "Msgs From Them": 0})
            x["Msgs From Me" if snd == me else "Msgs From Them"] += 1
            x["Last Talk"] = r["DATE"][:10]
            x["Last From"] = "me" if snd == me else "them"
            x["Thread URL"] = f"https://www.linkedin.com/messaging/thread/{r['CONVERSATION ID']}/"
    for x in hist.values():
        x["History"] = ("Reply owed" if x["Last From"] == "them"
                        else "Talked before" if x["Msgs From Them"] else "No reply yet")
    return hist


def parse_export(folder, headlines=None):
    """LinkedIn's data export folder: Connections.csv (+ messages.csv), with headlines merged in where known."""
    folder = Path(folder)
    lines = (folder / "Connections.csv").read_text(encoding="utf-8-sig").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("First Name"))
    heads = {}
    if headlines and Path(headlines).exists():
        heads = {norm_url(p["Profile URL"]): p for p in parse_csv(headlines)}
    hist = message_history(folder)
    out = []
    for r in csv.DictReader(lines[start:]):
        url = norm_url(r.get("URL"))
        name = f"{(r.get('First Name') or '').strip()} {(r.get('Last Name') or '').strip()}".strip()
        if not url or not name:
            continue  # hidden or deleted accounts
        hp = heads.get(url, {})
        co, pos = (r.get("Company") or "").strip(), (r.get("Position") or "").strip()
        try:
            conn = datetime.strptime(r["Connected On"].strip(), "%d %b %Y").date().isoformat()
        except ValueError:
            conn = r["Connected On"].strip()
        out.append({"Name": name, "Profile URL": url, "Message URL": hp.get("Message URL", ""),
                    "Headline": hp.get("Headline") or (f"{pos} at {co}" if pos and co else pos or co),
                    "Export Company": co, "Export Position": pos, "Connected On": conn, **hist.get(url, {})})
    return out


def current_role(headline):
    """First segment that names a current employer: ('Backend Engineer', 'Paysky')."""
    segs = [x for x in SEG.split(headline) if x]
    for seg in segs:
        if re.match(r"^\s*(ex|former|prev)", seg, re.I):
            continue
        m = AT.match(seg)
        if m and m.group("co").strip():
            title = m.group("title").strip(" -–|") or segs[0]
            co = re.sub(r"\s+(&|and)\s+.*$", "", m.group("co")).strip(" -–.")
            return title, co
    return (segs[0] if segs else headline), ""


def ex_target_of(text):
    """Only counts a target named right after ex- / former / prev (not 'AWS certified')."""
    for m in re.finditer(r"(?:\bex|former|prev)[\s\-.@]*(?:[\w ]+?\s*@\s*)?([\w&.]+(?:[\s,&]+[\w.]+){0,3})", text, re.I):
        t = target_of(m.group(1), strip_ex=False)
        if t:
            return t
    return ""


def target_of(text, strip_ex=True):
    if strip_ex:
        text = re.sub(r"\b(ex|former|prev)[\s\-.@]*\S+", "", text, flags=re.I)
    for name, pat in TARGETS.items():
        if re.search(pat, text, re.I):
            return name
    return ""


def first_name(name):
    n = re.sub(r"^(eng|dr)\.?\s*", "", name, flags=re.I).split()
    return n[0].capitalize() if n else name


ME = "final-year CS student at FCIS Ain Shams, working on backend (NestJS/Postgres, building a multi-tenant SaaS)"


# (headline pattern, technical topic in English, same topic in Egyptian Arabic)
TECH_TOPICS = [
    (r"postgres", "Postgres in production: indexes, query plans, MVCC", "Postgres في الـ production: الـ indexes والـ query plans"),
    (r"kafka|rabbitmq|event[- ]driven|temporal|queue", "event-driven systems and message queues", "الـ event-driven systems والـ message queues"),
    (r"distributed|microservice", "microservices vs. a modular monolith", "الـ microservices مقابل الـ modular monolith"),
    (r"system design|architect|scalab", "system design and architecture trade-offs", "الـ system design وقرارات الـ architecture"),
    (r"multi-?tenant|saas", "multi-tenant SaaS design", "تصميم SaaS multi-tenant"),
    (r"fintech|payment|bank|lending|loan", "FinTech and payment systems", "أنظمة الـ FinTech والـ payments"),
    (r"nestjs|node", "NestJS / Node.js backend patterns", "الـ patterns في NestJS و Node.js"),
    (r"\.net|asp\.net|c#", ".NET backend and Clean Architecture", "الـ .NET backend والـ Clean Architecture"),
    (r"java|spring", "Spring Boot / Java backend", "الـ Java و Spring Boot backend"),
    (r"laravel|php", "Laravel / PHP at scale", "Laravel و PHP على scale كبير"),
    (r"\bgo\b|golang|rust", "Go / Rust for backend services", "Go و Rust في الـ backend"),
    (r"kubernetes|k8s|terraform|devops|sre|site reliability|ci/cd", "CI/CD, Kubernetes and reliability", "الـ CI/CD والـ Kubernetes والـ reliability"),
    (r"cloud|aws|gcp|azure", "cloud infrastructure (AWS / GCP / Azure)", "الـ cloud infrastructure"),
    (r"\bqa\b|test|istqb|selenium|quality", "API testing and test automation", "الـ API testing والـ test automation"),
    (r"rag|llm|genai|agentic|\bai\b|machine learning|\bml\b", "putting LLM / RAG features into production", "إزاي الـ LLM والـ RAG بيدخلوا production"),
    (r"data engineer|etl|\bbi\b|analytics|data ", "data pipelines and analytics", "الـ data pipelines والـ analytics"),
    (r"icpc|ecpc|acpc|codeforces|competitive", "problem solving and interview-style DSA", "الـ problem solving وتحضير الـ DSA"),
    (r"security|soc\b|cyber|pentest|grc|appsec", "backend security (auth, OWASP)", "الـ security في الـ backend (auth و OWASP)"),
    (r"react|angular|vue|next|frontend|front-end", "API design between frontend and backend", "تصميم الـ APIs بين الـ frontend والـ backend"),
    (r"flutter|android|ios|mobile|kotlin|swift", "backend APIs for mobile apps", "الـ backend APIs للـ mobile apps"),
]

NON_TECH = {
    "Target": ["their interview process and prep timeline", "what new grads do in their first year on the team",
               "their path into the company"],
    "Recruiter / HR": ["the 2027 new-grad hiring timeline", "what they screen for on a junior backend CV",
                       "which roles and companies they recruit for"],
    "Senior / Lead Engineer": ["how they grew from junior to senior", "how they keep learning",
                               "mistakes they'd tell a new grad to avoid"],
    "Leader / Founder": ["what makes a junior stand out to them", "startup vs. big company for a first job",
                         "how they built their team"],
    "Engineer": ["their path into this role (internships, ITI/NTI, side projects)", "what their day-to-day looks like",
                 "how they prepared for interviews"],
}

PLAN_STEPS = {
    "Target": ("Get insider interview insight, then a referral at {target}",
               "1) Msg 1: interview question  2) Use their answer, ask one follow-up on {topic}  "
               "3) Comment on their posts 1-2x/month  4) After a real exchange: 15-min call  "
               "5) When {target} opens a matching role: ask for a referral (job ID + CV + 3-line summary)"),
    "Recruiter / HR": ("Be on their shortlist when junior backend roles open",
                       "1) Msg 1: hiring-timeline question  2) Ask what they look for on junior CVs  "
                       "3) Send CV only when they ask or a role opens  4) Update every ~6 weeks with one win  "
                       "5) Apply through them, mentioning the conversation"),
    "Senior / Lead Engineer": ("Mentor-style advice on backend depth",
                               "1) Msg 1: one-skill question  2) Act on the advice and tell them  "
                               "3) Share a write-up on {topic}, ask for feedback  4) 15-min call  "
                               "5) Ask about openings on their team later"),
    "Leader / Founder": ("Visibility with a hiring decision-maker",
                         "1) Msg 1: what makes juniors stand out  2) Show you acted on it (project / write-up)  "
                         "3) Engage with their posts  4) Ask if they hire juniors or know who does"),
    "Engineer": ("Peer relationship: tips, job leads, a future referral",
                 "1) Msg 1: question about {topic} or their path  2) Swap resources / problem lists  "
                 "3) Engage with posts  4) Ask about openings at their company when relevant"),
}


def plan_key(cat):
    return "Target" if cat.startswith("Target") else cat if cat in PLAN_STEPS else "Engineer"


def messages(r):
    fn, co = first_name(r["Name"]), r["Company"] or "your company"
    co_ar = r["Company"] or "شغلك الحالي"
    cat, h = r["Category"], r["Headline"]
    topics = [(en, ar) for pat, en, ar in TECH_TOPICS if re.search(pat, h, re.I)]
    t_en, t_ar = topics[0] if topics else ("backend engineering", "الـ backend")
    key = plan_key(cat)
    target = r.get("Target Company") or co
    # Written in Yosef's own voice (see E:\Yosef\Plan\Yousef_Talk_Way.md). Most of these people accepted a request
    # long ago and won't remember it, so each first message re-introduces him, gives the reason (the market, the AI
    # bubble, getting ready before graduating in June 2027, Noon first), then asks for advice from their experience.
    # Anything addressed to the reader stays gender-neutral.
    t_ar = t_ar.replace("الـ ", "ال ")
    tgt = r.get("Target Company") or ""
    company_ar = r["Company"] or ""
    at_en = f" at {r['Company']}" if r["Company"] else ""
    at_ar = f" في {company_ar}" if company_ar else ""
    hi_ar = f"السلام عليكم يا {fn}\n"
    hi_en = f"Hi {fn}, hope you're doing well.\n"
    hist = r.get("History", "")
    open_ar = {"Talked before": "اخبارك ايه؟ احنا كنا اتكلمنا هنا قبل كده، فحبيت احكيلك انا فين دلوقتي. انا",
               "No reply yet": "انا كنت بعتلك رسالة من فترة ويمكن ضاعت وسط الرسايل، فحبيت اعرف بنفسي تاني. انا يوسف",
               "Reply owed": "اسف جدا اني اتأخرت في الرد علي رسالتك، الفترة اللي فاتت كانت مزحومة. انا يوسف",
               }.get(hist, "انا كنت عملتلك connection من فترة ومعرفتش بنفسي وقتها. انا يوسف")
    open_en = {"Talked before": "We talked here a while back, and I wanted to update you on where I am now. I'm",
               "No reply yet": "I messaged you a while back and it probably got buried, so let me introduce myself again. I'm Yosef,",
               "Reply owed": "Sorry for the very late reply to your message; the last while has been busy. I'm Yosef,",
               }.get(hist, "I sent you a connection request a while ago and never introduced myself. I'm Yosef,")
    intro_ar = (f"{hi_ar}{open_ar} في اخر سنة في حاسبات ومعلومات "
                f"عين شمس وباذن الله هتخرج شهر 6 الجاي، وكنت شغال علي ال Track ال Backend بـ NestJS و Postgres وببني "
                f"SaaS multi-tenant. زي ما الكل شايف ال Market وال AI bubble، ال junior لازم يبقي متمكن من حاجات كتير "
                f"قبل ما يخبط في ال Market، فانا السنة دي بجهز نفسي للسوق قبل التخرج.")
    intro_en = (f"{hi_en}{open_en} in my final "
                f"year of CS at FCIS Ain Shams, graduating in June inshallah. I've been on the backend track with NestJS "
                f"and Postgres, and I'm building a multi-tenant SaaS. With the market the way it is and the AI bubble, "
                f"a junior needs a lot more under their belt before applying, so this year I'm getting myself ready "
                f"before I graduate.")
    if tgt:
        dream_ar = (f" و {tgt} طبعا من الشركات اللي الواحد يتمني يشتغل فيها ويتعامل مع community helpful ومهندسين علي "
                    f"اعلي مستوي زي حضرتك.")
        dream_en = (f" {tgt} is one of the places I'd really love to work, with a helpful community and strong engineers "
                    f"like you.")
    else:
        dream_ar = " و Noon طبعا من اول الشركات اللي في بالي."
        dream_en = " Noon is at the top of my list."
    if key == "Recruiter / HR" and tgt:  # recruiters aren't engineers
        dream_ar = f" و {tgt} طبعا من الشركات اللي الواحد يتمني يشتغل فيها ويتعامل مع community helpful وناس علي اعلي مستوي."
        dream_en = f" {tgt} is one of the places I'd really love to work."
    ask_ai_ar = " ومحتاج اذاكر topics اكتر ولا ابقي بستخدم ال AI احسن؟"
    ask_ai_en = " And should I spend more time studying topics, or get better at using AI?"

    if re.search(r"pentavalue", h, re.I):
        ar = (f"{hi_ar}اخبارك ايه؟ بقالنا فترة من ايام PentaValue. انا في اخر سنة وباذن الله هتخرج شهر 6 الجاي، "
              f"والسنة دي بجهز نفسي للسوق قبل التخرج و Noon طبعا من اول الشركات اللي في بالي. ولأننا اشتغلنا "
              f"سوا، لو ينفع رأي حضرتك بصراحة في ال CV بتاعي هيفرق معايا جدا.")
        en = (f"{hi_en}It's been a while since PentaValue. I'm in my final year now and graduating in June inshallah, "
              f"and this year I'm getting myself ready for the market, with Noon at the top of my list. Since you've "
              f"seen my work up close, would you be open to giving me honest feedback on my CV?")
    elif key == "Recruiter / HR":
        ar = (f"{intro_ar}{dream_ar if tgt else ''} فكنت حابب اسأل حضرتك: ال junior / new-grad backend roles{at_ar} "
              f"بتفتح امتي عادة؟ وايه اكتر حاجة بتدوروا عليها في CV ال junior؟")
        en = (f"{intro_en}{dream_en if tgt else ''} So I wanted to ask: when do you usually open junior or new-grad "
              f"backend roles{at_en}? And what do you look for most in a junior's CV?")
    elif key == "Target":
        ar = (f"{intro_ar}{dream_ar} فبناءا علي تجربة حضرتك ورايك، ممكن ا plan الموضوع ده ازاي؟ والإنترفيو كان مركز "
              f"اكتر علي ايه، DSA ولا System Design ولا المشاريع؟{ask_ai_ar}")
        en = (f"{intro_en}{dream_en} Based on your experience, how would you plan this year? What did the interview "
              f"focus on most: DSA, system design, or projects?{ask_ai_en}")
    elif key == "Leader / Founder":
        ar = (f"{intro_ar}{dream_ar} فبناءا علي خبرة حضرتك، لما بتعينوا junior engineers ايه اكتر حاجة بتخلي حد يلفت "
              f"نظركم؟ ومحتاج اركز علي ايه السنة دي؟")
        en = (f"{intro_en}{dream_en} From your experience hiring juniors, what makes someone stand out to you? "
              f"And what should I focus on this year?")
    elif key == "Senior / Lead Engineer":
        ar = (f"{intro_ar}{dream_ar} شفت ان شغل حضرتك فيه {t_ar}، فبناءا علي خبرة حضرتك ايه المهارة اللي تستاهل اركز "
              f"فيها قبل التخرج؟{ask_ai_ar}")
        en = (f"{intro_en}{dream_en} I saw your work involves {t_en}. From your experience, what's the one skill "
              f"worth going deep on before I graduate?{ask_ai_en}")
    elif topics:
        ar = (f"{intro_ar}{dream_ar} شفت ان البروفايل بتاع حضرتك فيه {t_ar}، فلو ينفع اسأل: ايه اهم نصيحة لحد لسه "
              f"بيدخل في ده؟{ask_ai_ar}")
        en = (f"{intro_en}{dream_en} I saw your profile mentions {t_en}. What's the one tip you'd give someone "
              f"getting into it?{ask_ai_en}")
    else:
        ar = (f"{intro_ar}{dream_ar} فلو ينفع اسأل: ايه اكتر حاجة ساعدت في الوصول لشغل حضرتك{at_ar}؟{ask_ai_ar}")
        en = f"{intro_en}{dream_en} If you don't mind me asking, what helped you most in landing your role{at_en}?{ask_ai_en}"

    fu1_ar = (f"{hi_ar}لسه نازل ببوست عن [الموضوع، مثلا ازاي استخدمت SKIP LOCKED في Postgres لـ job queue]: [link]، "
              f"قلت ممكن يفيد حضرتك. ولو فيه وقت للسؤال اللي فوق هكون شاكر جدا.")
    fu1_en = (f"{hi_en}I just posted about [topic, e.g. how I used SKIP LOCKED in Postgres for a job queue]: [link]. "
              f"Thought it might be useful to you. And if you get a minute for my question above, I'd really appreciate it.")
    fu2_ar = (f"{hi_ar}عارف ان وقت حضرتك ضيق ودي اخر رسالة مني. لو في اي وقت فيه 10 دقايق لمكالمة صغيرة عن الشغل"
              f"{at_ar or ' عند حضرتك'}، هتفرق معايا جدا. وفي كل الاحوال ربنا يوفق حضرتك.")
    fu2_en = (f"{hi_en}I know you're busy, so this is my last message. If you ever have 10 minutes for a short call "
              f"about your work{at_en}, it would mean a lot. Either way, all the best.")

    goal, steps = PLAN_STEPS[key]
    fmt = {"target": target, "topic": t_en, "company": co}
    non_tech = list(NON_TECH[key])
    if re.search(r"ain shams|\basu\b|fcis", h, re.I):
        non_tech.append("FCIS / Ain Shams: courses, professors, graduation project advice")
    if r.get("Ex-target"):
        non_tech.append(f"their time at {r['Ex-target']} and why they moved")
    formal = (key in ("Recruiter / HR", "Leader / Founder")
              or r.get("Level") in ("Senior", "Lead / Manager", "Executive")
              or r.get("Target Company") in ("Google", "Microsoft", "Amazon"))  # may not be Egyptian
    return {
        "Relationship Goal": goal.format(**fmt),
        "Game Plan": steps.format(**fmt),
        "Technical Topics": ("n/a: keep it about hiring and your profile" if key == "Recruiter / HR"
                             else " · ".join(en for en, _ in topics[:3]) or "their stack and day-to-day work"),
        "Non-Technical Topics": " · ".join(non_tech),
        "Suggested Language": "English (professional)" if formal else "Arabic (Egyptian) — or English if they post in English",
        "Message 1 (EN)": en, "Message 1 (AR)": ar,
        "Follow-up 1 (EN)": fu1_en, "Follow-up 1 (AR)": fu1_ar,
        "Follow-up 2 (EN)": fu2_en, "Follow-up 2 (AR)": fu2_ar,
    }


def analyse(p):
    h = p["Headline"]
    title, company = current_role(h)
    company = p.get("Export Company") or company
    title = p.get("Export Position") or title
    r = dict(p, **{"Title": title, "Company": company})
    if p.get("Thread URL"):
        r["Message URL"] = p["Thread URL"]  # open the existing conversation
    if not h or h.strip("- ") == "":
        return r, "No headline"
    works = company and WORKING.search(title) and not NOT_JOB.search(title)
    if STUDENT.search(h) and not STILL_WORKS_STUDENT_OK.search(h) and not works:
        r["Note"] = ", ".join(t for t, pat in TARGETS.items() if re.search(pat, h, re.I))
        return r, "Student"
    if not TECH.search(h) and not TECH.search(title) and not target_of(company):
        return r, "Not tech / not relevant"
    r["Department"] = classify(h, DEPARTMENTS, "Other")
    r["Level"] = classify(title, LEVELS, "Mid")
    if r["Level"] == "Student":
        return r, "Student"
    r["Target Company"] = target_of(company) or ""
    r["Ex-target"] = "" if r["Target Company"] else ex_target_of(h)
    alum = bool(re.search(r"ain shams|\basu\b|fcis", h, re.I))
    penta = bool(re.search(r"pentavalue", h, re.I))

    if r["Department"] == "Recruiting / HR":
        r["Category"] = "Recruiter / HR"
    elif r["Department"] == "Leadership / Founder" or r["Level"] == "Executive":
        r["Category"] = "Leader / Founder"
    elif r["Target Company"]:
        r["Category"] = f"Target: {r['Target Company']}"
    elif r["Level"] in ("Senior", "Lead / Manager"):
        r["Category"] = "Senior / Lead Engineer"
    else:
        r["Category"] = "Engineer"

    score = 0
    if r["Target Company"]:
        score += 10
    if r["Ex-target"]:
        score += 4
    if r["Category"] == "Recruiter / HR":
        score += 6 + (2 if re.search(r"technical|tech", h, re.I) else 0)
    if alum:
        score += 4
    if penta:
        score += 3
    elite = re.search(r"world finalist|postgresql contributor|postgres contributor", h, re.I)
    if elite:
        score += 6
    if r["Level"] == "Intern":
        score -= 2
    hist = p.get("History", "")
    score += {"Reply owed": 8, "Talked before": 4}.get(hist, 0)
    if not TECH.search(h):
        score -= 4
    score += {"Backend": 3, "Full Stack": 3, "Software Engineering (general)": 2,
              "DevOps / Cloud / SRE": 2}.get(r["Department"], 0)
    score += {"Senior": 2, "Lead / Manager": 3, "Executive": 2, "Mid": 1, "Junior": 1}.get(r["Level"], 0)
    r["Priority"] = score
    r["Tier"] = "A" if score >= 12 else "B" if score >= 6 else "C"
    r["Why"] = ", ".join(x for x in [
        f"works at {r['Target Company']}" if r["Target Company"] else "",
        f"ex-{r['Ex-target']}" if r["Ex-target"] else "",
        "Ain Shams alum" if alum else "",
        "ex-colleague (PentaValue)" if penta else "",
        "ICPC World Finalist / Postgres contributor" if elite else "",
        {"Reply owed": "they wrote last: reply owed", "Talked before": "you've talked before",
         "No reply yet": "no reply to your last message"}.get(hist, ""),
        "recruiter" if r["Category"] == "Recruiter / HR" else "",
        r["Level"].lower() if r["Level"] in ("Senior", "Lead / Manager", "Executive") else "",
        r["Department"] if r["Department"] in ("Backend", "Full Stack", "DevOps / Cloud / SRE") else "",
    ] if x)
    r.update(messages(r))
    r.update(OVERRIDES.get(norm_url(r["Profile URL"]), {}))  # hand-written messages win
    return r, None


COLS = ["Batch #", "Msg 1 Date", "Day", "Tier", "Priority", "Name", "Category", "Company", "Title",
        "Department", "Level", "Why", "Profile URL", "Message URL", "Connected On",
        "Relationship Goal", "Technical Topics", "Non-Technical Topics", "Game Plan", "Suggested Language",
        "Message 1 (EN)", "Message 1 (AR)", "Msg 1 Sent (Y/N)",
        "Follow-up 1 Date", "Follow-up 1 (EN)", "Follow-up 1 (AR)", "FU1 Sent (Y/N)",
        "Follow-up 2 Date", "Follow-up 2 (EN)", "Follow-up 2 (AR)", "FU2 Sent (Y/N)", "Replied (Y/N)", "Call Date",
        "Referral Asked (Job ID)", "Status", "Notes", "Headline", "History", "Last Talk", "Msgs From Them"]
KEEP = ["Batch #", "Msg 1 Date", "Day", "Follow-up 1 Date", "Follow-up 2 Date", "Msg 1 Sent (Y/N)",
        "FU1 Sent (Y/N)", "FU2 Sent (Y/N)", "Replied (Y/N)", "Call Date", "Referral Asked (Job ID)", "Status", "Notes"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html_file", help="LinkedIn export folder, the console CSV, or the saved Connections page")
    ap.add_argument("--headlines", default=r"C:\Users\Yousef\Downloads\linkedin-connections (7).csv",
                    help="Console CSV with headlines, merged into an export folder by profile link")
    ap.add_argument("--start", default=(date.today() + timedelta(days=1)).isoformat())
    ap.add_argument("--per-day", type=int, default=5)
    args = ap.parse_args()

    src = args.html_file
    people = (parse_export(src, args.headlines) if Path(src).is_dir()
              else parse_csv(src) if src.lower().endswith(".csv") else parse_cards(src))
    if not people:
        sys.exit("No connection cards found. Save the Connections page with Ctrl+S (Webpage, Complete).")

    keep, skip = [], []
    for p in people:
        r, reason = analyse(p)
        (skip.append(dict(r, Reason=reason)) if reason else keep.append(r))

    old = {}
    if PLAN.exists():
        with PLAN.open(encoding="utf-8-sig") as f:
            old = {r["Profile URL"]: r for r in csv.DictReader(f)}

    keep.sort(key=lambda x: -x["Priority"])
    # People you've already messaged keep their dates and notes; everyone else is (re)scheduled by priority,
    # so a newly found Noon engineer jumps ahead of an old tier-C row.
    def started(o):
        return (o.get("Msg 1 Sent (Y/N)", "").strip().upper().startswith("Y")
                or o.get("Status", "Not contacted") not in ("", "Not contacted", "Pool (tier C)"))
    planned = [r for r in keep if r["Profile URL"] in old and started(old[r["Profile URL"]])]
    new = [r for r in keep if r not in planned]
    for r in planned:
        r.update({k: old[r["Profile URL"]].get(k, "") for k in KEEP})
    for r in new:  # keep anything typed in Notes even if not contacted yet
        if r["Profile URL"] in old:
            r["Notes"] = old[r["Profile URL"]].get("Notes", "")

    day = next_work_day(max([datetime.strptime(args.start, "%Y-%m-%d").date()] +
                            [datetime.strptime(r["Msg 1 Date"], "%Y-%m-%d").date() + timedelta(days=1)
                             for r in planned]))
    batch = max([int(r["Batch #"]) for r in planned if r["Batch #"]] or [0]) + 1
    # Only tiers A and B get dates (5 a day would take tier C past graduation); tier C waits in a pool.
    pool = [r for r in new if r["Tier"] == "C"]
    new = [r for r in new if r["Tier"] != "C"]
    for r in pool:
        r.update({"Batch #": "", "Msg 1 Date": "", "Day": "", "Follow-up 1 Date": "", "Follow-up 2 Date": "",
                  "Status": "Pool (tier C)"})
    for i, r in enumerate(new):
        if i and i % args.per_day == 0:
            day, batch = next_work_day(day + timedelta(days=1)), batch + 1
        r.update({"Batch #": batch, "Msg 1 Date": day.isoformat(), "Day": day.strftime("%a"),
                  "Follow-up 1 Date": next_work_day(day + timedelta(days=5)).isoformat(),
                  "Follow-up 2 Date": next_work_day(day + timedelta(days=14)).isoformat(),
                  "Status": "Not contacted"})

    rows = sorted(planned + new + pool, key=lambda r: (r["Msg 1 Date"] or "9999", -int(r["Priority"])))
    last_date = max([r["Msg 1 Date"] for r in rows if r["Msg 1 Date"]] or ["-"])
    with PLAN.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    with SKIPPED.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["Reason", "Note", "Name", "Headline", "Profile URL", "Connected On"],
                           extrasaction="ignore")
        w.writeheader()
        w.writerows(sorted(skip, key=lambda r: r["Reason"]))

    # One full sheet with everybody (students and skipped people included)
    full = sorted(keep + skip, key=lambda r: (r.get("Reason", "") != "", -int(r.get("Priority", 0) or 0)))
    for r in full:
        r.setdefault("Department", classify(r["Headline"], DEPARTMENTS, "Other"))
        r.setdefault("Level", "Student" if r.get("Reason") == "Student" else classify(r["Title"], LEVELS, "Mid"))
        r["In Plan"] = "No: " + r["Reason"] if r.get("Reason") else "Yes"
        r["Company Source"] = ("LinkedIn export" if r.get("Export Company") else "headline" if r["Company"]
                               else "MISSING: check profile")
    with ALL.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, extrasaction="ignore", fieldnames=[
            "Name", "Company", "Title", "Department", "Level", "Category", "Tier", "Priority", "Why",
            "In Plan", "Company Source", "Headline", "Profile URL", "Message URL", "Connected On",
            "History", "Last Talk", "Msgs From Me", "Msgs From Them"])
        w.writeheader()
        w.writerows(full)

    from collections import Counter
    print(f"Read {len(people)} connections: {len(keep)} in the plan, {len(skip)} skipped")
    print("Skipped:", dict(Counter(r["Reason"] for r in skip)))
    print("Tiers:", dict(Counter(r["Tier"] for r in keep)))
    print("Categories:", dict(Counter(r["Category"] for r in keep)))
    print(f"{len(new)} newly scheduled, {len(planned)} kept from before, {len(pool)} in the tier-C pool. "
          f"Scheduled plan ends {last_date}")


if __name__ == "__main__":
    main()
