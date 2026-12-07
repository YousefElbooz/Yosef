# Connection Engagement Guide / دليل التواصل مع الـ Connections

This guide goes with **LinkedIn_Engagement_Plan.csv**. The sheet tells you **who** to message each day and gives each person their own goal, topics and messages. This guide tells you **how** to turn a first message into a relationship that can lead to a referral.

Rebuild the sheet any time (your progress is kept):
```powershell
python E:\Yosef\Plan\tools\build_engagement_plan.py "$env:USERPROFILE\Downloads\linkedin-connections (7).csv"
```

---

## 1. Your current network at a glance

| Group | People | Goal | Done by (5/day) |
|---|---|---|---|
| **Tier A**: work at Noon (19), _VOIS (21), Ejada (13), Siemens (8), Microsoft (5), Google (4), Amazon (3) | 56 | Interview insight, then a referral | 15 Dec 2026 |
| **Tier B**: recruiters, seniors and leads, founders, Ain Shams alumni, PentaValue ex-colleagues, ICPC finalists | 135 | Shortlists, advice, references | 11 Feb 2027 |
| **Tier C**: other working engineers | 795 | Peer network, job leads | Do selectively |
| Students / non-tech (in LinkedIn_Skipped.csv) | 394 | Not now | — |

**Rule:** finish A and B before touching C. From C, only message people at companies you'd actually like to join.

---

## 2. The 5 stages of every relationship

| Stage | What you do | When | Done when |
|---|---|---|---|
| **1. Open** | Send Message 1 (from the sheet). One small, easy question. | Msg 1 Date | They reply, or follow-up 2 is sent |
| **2. Exchange** | Thank them, use their answer, ask *one* follow-up about their **Technical Topic**. | Same day they reply | 2-3 back-and-forth messages |
| **3. Give** | Share something useful: a write-up, a problem list, a resource on their topic. | Within 2 weeks | They react or reply |
| **4. Call** | Ask for 15 minutes. Prepare 3 questions from the **Non-Technical Topics** column. | After a real exchange | Call done + thank-you sent |
| **5. Ask** | Referral (Tier A), shortlist (recruiters), CV review / reference (PentaValue, seniors). | When a matching role opens | Referral given or declined |

**Between stages:** comment on their posts 1-2 times a month (a real sentence, not "Congrats!"). Every ~6 weeks, send everyone who replied a 2-line update.

**No reply after follow-up 2:** stop messaging. Keep commenting on their posts. Many people reply weeks later.

---

## 3. Which language to use

The sheet's **Suggested Language** column is a starting point. Before sending, check their profile:

| Use **English (professional)** | Use **Arabic (Egyptian)** |
|---|---|
| Recruiters and HR | Peers and engineers at your level |
| Seniors, leads, managers, founders | Ain Shams / FCIS alumni |
| Google, Microsoft, Amazon (often not Egyptian) | People who post in Arabic |
| Anyone whose posts are in English | ITI / NTI / competitive-programming community |
| Anyone whose name or location isn't Egyptian | |

**If you're not sure, use English.** Once someone replies in Arabic, switch to Arabic.

**Arabic tips:**
- Keep technical words in English (Backend, System Design, Postgres). That's how Egyptian engineers actually talk.
- The Arabic messages are written so they **don't assume the reader's gender**. Keep it that way when you edit: say "شغلك" and "من خبرتك", not "شايف" or "شايفة".
- Use "حضرتك" for seniors and managers if you want it more formal.

---

## 4. Playbook by category

### A. People at your target companies (Noon, _VOIS, Ejada, Siemens, Microsoft, Google, Amazon)
**Goal:** understand their hiring process, then get a referral.

**Technical topics:** their team's stack (from the sheet), how they handle scale, what the interview's system-design round looks like.
**Non-technical topics:** interview process and timeline, what new grads do in year 1, how they got in.

**When they reply (Stage 2):**
- EN: *"That's really helpful, thank you! I'll focus more on [their answer]. One more if that's OK: how long did you prepare, and what resource helped most?"*
- AR: *"ده مفيد جداً، شكراً! هركز أكتر على [إجابتهم]. سؤال أخير لو ينفع: التحضير خد قد إيه، وإيه أكتر resource ساعد؟"*

**Asking for a referral (Stage 5, only after a real exchange):**
- EN: *"Hi [Name], [Company] just opened [Role, job ID XXXX]. I think I'm a good fit because [one line, e.g. multi-tenant Postgres SaaS in production + FinTech work at PentaValue]. Would you be comfortable referring me? I've attached my CV and a 3-line summary to make it easy. Totally understand if not."*
- AR: *"أهلاً يا [الاسم]، [الشركة] نزلت [الـ Role، job ID XXXX]. حاسس إني مناسب لأن [سطر واحد، مثلاً SaaS multi-tenant على Postgres في production + شغل FinTech في PentaValue]. لو مفيش مشكلة في الـ referral، باعت الـ CV وملخص في 3 سطور يسهّل الموضوع. ولو مش مناسب، مفيش أي مشكلة خالص."*

> Note: "حاسس" and "مناسب" describe *you*, so they're fine. Edit them if you prefer other forms.

### B. Recruiters and HR (84 people)
**Goal:** be on their shortlist when junior backend roles open.

**Topics:** the 2027 new-grad hiring timeline, what they screen for on junior CVs, which companies they recruit for. **No technical deep-dives.**

**When they reply:**
- EN: *"Thank you! Would it be OK if I send you my CV when [month] comes, or is there a specific role I should watch for now?"*
- AR: *"شكراً جداً! ينفع أبعت الـ CV لما ييجي [الشهر]، ولا في role معين أتابعه من دلوقتي؟"*

**Do:** send your CV only when they ask or a role opens. Mention the conversation when you apply.
**Don't:** send "any opportunities?" with nothing else.

### C. Senior engineers, leads, architects (137 people)
**Goal:** mentor-style advice. They become references and point you to openings later.

**Technical topics:** taken from their headline (Postgres, distributed systems, .NET, Kafka...).
**Non-technical topics:** how they grew from junior to senior, how they keep learning, mistakes to avoid.

**The move that wins seniors:** act on their advice, then tell them.
- EN: *"Hi [Name], you told me to focus on [X]. I spent the last 3 weeks on it and wrote this up: [link]. Would love your honest feedback."*
- AR: *"أهلاً يا [الاسم]، النصيحة كانت إني أركز على [X]. اشتغلت عليها آخر 3 أسابيع وكتبت عنها هنا: [link]. يهمني جداً رأيك بصراحة."*

### D. Founders, CTOs, directors (61 people)
**Goal:** be visible to people who decide who gets hired.

**Topics:** what makes juniors stand out to them, startup vs. big company for a first job, how they built their team.
**Best follow-up:** show progress (Dentafolio, a write-up), then ask: *"Do you hire junior backend engineers, or know a team that does?"* / *"بتعيّنوا junior backend engineers، أو تعرف فريق بيعيّن؟"*

### E. PentaValue ex-colleagues
**Goal:** CV feedback, LinkedIn recommendations, references for Noon / _VOIS / Ejada.
They already know your work, so be direct. Ask for a **LinkedIn recommendation** while your work is fresh in their minds.
- EN: *"Would you be open to writing me a short LinkedIn recommendation about the FinTech work we did together? Happy to write one for you too."*
- AR: *"ينفع recommendation قصيرة على LinkedIn عن شغل الـ FinTech اللي عملناه سوا؟ وأنا كمان أكتب لك واحدة بكل سرور."*

### F. Peer engineers (Tier C)
**Goal:** peers who share job leads, swap resources and refer each other.
**Topics:** their stack (from the sheet), their path (ITI/NTI, internships), interview prep.
**Give first:** your NeetCode progress, Postgres notes, or a problem list. Peers remember who helped them.

---

## 5. The 15-minute call

**Asking for it:**
- EN: *"Would you be open to a 15-minute call sometime next week? I'd love to hear how your team works. Totally fine if not."*
- AR: *"لو ينفع مكالمة 15 دقيقة الأسبوع الجاي، حابب أسمع عن طريقة شغل الفريق. ولو مش مناسب، مفيش أي مشكلة."*

**Agenda (keep to 15 minutes):**
1. 1 minute: who you are (backend, Dentafolio, graduating July 2027).
2. 10 minutes: 3 questions from their **Non-Technical Topics** plus 1 from **Technical Topics**.
3. 2 minutes: *"What would make a new grad stand out on your team?"*
4. 1 minute: thank them. Don't ask for a referral on the first call.

**Same day:** a thank-you message with one thing you'll do because of the call.

---

## 6. The update message (every ~6 weeks, to everyone who replied)
- EN: *"Hi [Name], a quick update since we talked: [I finished NeetCode 150 / presented SolarSense / published a post on Postgres MVCC]. Thanks again for your advice on [their tip]. It really helped."*
- AR: *"أهلاً يا [الاسم]، تحديث سريع من آخر مرة اتكلمنا: [خلصت NeetCode 150 / قدمت SolarSense / نشرت بوست عن Postgres MVCC]. شكراً تاني على نصيحة [النصيحة]، فرقت معايا فعلاً."*

---

## 7. Daily routine (30 minutes, Sunday-Thursday)

1. **Filter the sheet** for today in `Msg 1 Date`, `Follow-up 1 Date` and `Follow-up 2 Date`.
2. **For each person (about 3 minutes):**
   - Open their **Profile URL**. Read their last post or experience section.
   - If **Company** says `MISSING: check profile`, type it in.
   - Pick **EN or AR**, then change one line of the message to mention something specific you saw.
   - Open the **Message URL**, paste, send. Mark `Sent = Y`.
3. **Reply to anyone who replied** (Stage 2). This matters more than new messages.
4. **Comment on 3 posts** from people in stages 2-4.

**Best time to send:** Sunday-Thursday, 10 AM-1 PM or 7-9 PM Cairo time. Not Friday.

**Weekly (Saturday, 10 minutes):** count messages sent, replies, calls, and referrals asked. Watch the trend, not single days.

---

## 8. Don'ts / ممنوعات
- Don't ask for a referral in the first message. / متطلبش referral في أول رسالة.
- Don't send your CV unless they ask. / متبعتش الـ CV غير لو اتطلب.
- Don't send more than 2 follow-ups. / متبعتش أكتر من 2 follow-up.
- Don't copy-paste without changing one line. / متبعتش الرسالة زي ما هي من غير تعديل سطر.
- Don't automate messages or profile visits. LinkedIn restricts accounts for it. / متستخدمش أي automation في الرسايل أو زيارة البروفايلات.
