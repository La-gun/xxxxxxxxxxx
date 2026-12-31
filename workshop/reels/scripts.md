# Short reels: scripts and rendered cuts

**For:** the WS-001 behavioural assessment venture · **Date:** 2026-11-30 · **Status:** drafts. Nothing is posted.

Three reels are rendered as 9:16 MP4s in `out/` (1080×1920, 30 fps, 21–25 s, silent track). Re-render with `python3 render.py`. The copy lives in `REELS` in `render.py` and mirrors this file, so edit both together. Three more reels exist as scripts only and need filming.

## Rules for every reel

These come from the board synthesis and the compliance memo:

- **Never claim the scores predict performance.** There is no validity evidence yet. Talk about the pilot, the format and the safeguards.
- **"About 12 minutes" and "under 3 MB" are design targets** from the CEO and board 90-day tests. They are not measured yet. Change the wording to "aims for" if a reviewer asks.
- **No logos or brand marks of real companies.** Facts about named firms carry an on-screen source line.
- **The Pidgin lines need a native speaker to check them** before posting.
- **`BRAND` in `render.py` is a placeholder** ("Frontline job simulations") until the venture has a name.

## Rendered

### 1. Employer: "Watch them do the job" (`out/reel-employer.mp4`, 24.6 s)

**Audience:** heads of support, operations and risk at fintech support teams and BPOs in Lagos.

| Time | On screen | Optional voiceover |
|---|---|---|
| 0–3 s | *HIRING SUPPORT AGENTS?* A CV can't show you how someone handles an **angry caller.** | Hiring support agents? A CV won't tell you how they handle an angry caller. |
| 3–6.4 s | Online screening tests are **easy to game.** ✕ AI answers ✕ Proxy test-takers ✕ Answers shared on WhatsApp | And online tests are easy to game. |
| 6.4–9 s | So watch them **do the job** instead. | So watch them do the job. |
| 9–13.4 s | Phone mock: "I sent ₦25,000 this morning and it hasn't arrived. This is my third call!" and three choices. The middle one highlights. | |
| 13.4–17 s | Built for your candidates: ✓ About 12 minutes ✓ Low-end Android ✓ English or Pidgin ✓ Under 3 MB of data | Twelve minutes, on a cheap Android phone, in English or Pidgin. |
| 17–20.6 s | Scores stay **hidden** from hiring until the validation study passes. We test fairness across languages and devices first. | |
| 20.6–24.6 s | Contact centre or support team in **Lagos?** We're choosing pilot partners for 2027. **[DM "PILOT"]** | |

**Caption:** Hiring 100+ support agents a year? We're looking for two Lagos teams to co-run a shadow pilot of our job simulations: scores are hidden from hiring and used only to test whether they work and whether they're fair. DM "PILOT". #CustomerSupport #Hiring #Lagos #BPO
**Ties to:** board action 3 (design-partner LOI) and action 8 (shadow pilot, n ≥ 150).

### 2. Candidate: "Show what you can do" (`out/reel-candidate.mp4`, 21 s)

**Audience:** job seekers for support roles. Post it **only once a pilot is running**, because before then there is no test to take.

| Time | On screen |
|---|---|
| 0–3 s | *FOR JOB SEEKERS* Applying for a **customer support** job? Here's what the new test looks like. |
| 3–6 s | No more… ✕ Trick maths ✕ Long essays ✕ "Pick your personality" |
| 6–10.4 s | Phone mock in Pidgin: "I don send ₦25,000 since morning, e never enter! Na third time I dey call!" and three choices. Under the phone: *No right personality. Just what you'd do.* |
| 10.4–13.8 s | You handle real situations: ✓ On your own phone ✓ In English or Pidgin ✓ About 12 minutes |
| 13.8–17.6 s | You're told **what data** we collect and why. A person reviews decisions, and you can ask for a review. |
| 17.6–21 s | Show what you **can do.** Not just what's on your CV. **[Coming 2027]** |

**Caption:** A new kind of job test: real customer situations on your phone, in English or Pidgin. No trick questions. #JobsInNigeria #CustomerService #Pidgin
**Compliance hook:** the human-review line depends on the human-review and appeal workflow the compliance memo lists as "must be new". Don't post until it exists.

### 3. Why now: the agent rule (`out/reel-whynow.mp4`, 23.2 s)

**Audience:** angels, accelerator panels and fintech operators. This is founder-brand, "building in public" content.

| Time | On screen |
|---|---|
| 0–2.8 s | *WHY NOW* Nigeria just changed the rules for **PoS agents.** |
| 2.8–6.2 s | **1 Apr 2026.** Each agent may serve **one** network only. *Source: CBN exclusivity rule, reported by TechCabal, Oct 2025* |
| 6.2–9.4 s | **400k+** agents in one network alone. *Source: Moniepoint figure, reported by TechCabal, Oct 2025* |
| 9.4–12.6 s | Each network now answers for its agents' **conduct.** |
| 12.6–16 s | Today's screening: ✕ Aptitude tests ✕ Easy to cheat ✕ Says little about conduct |
| 16–19.6 s | We're building short **behavioural job simulations.** Offline on low-end Android. Validated before any score is used. |
| 19.6–23.2 s | Follow the **validation study.** Building in public from Lagos. **[Follow along]** |

**Caveat:** growth marks CBN enforcement as **[V]**. "Answers for its agents' conduct" is the growth seat's reading of the rule, not the rule's wording. Keep the source lines on screen.

## Scripts only (for filming)

These need a person on camera or screen recordings. Shoot them on a phone with natural light and burn in captions, since most viewers watch muted.

### 4. Founder: "Why I'm not building another aptitude test" (30–40 s, talking head)

- **Hook (0–3 s):** "Most job tests in Nigeria can be passed by someone else, or by ChatGPT."
- **Beat 1:** Prep sites sell the answers. Proxy test-takers are the bigger threat than AI. *(on-screen: "Proxy test-takers > AI", per CTO memo)*
- **Beat 2:** "So I'm building the opposite: short simulations of the actual job. An angry customer. A failed transfer. A cash mismatch."
- **Beat 3:** "And no score gets used on a real person until we've shown it's reliable and fair across English and Pidgin."
- **CTA:** "Follow if you want to see the study, results and all."

### 5. "Spot the better answer" (15–20 s, interactive)

- Screen-record one scenario from the prototype. Pause on the three choices: "Which would you pick? Comment A, B or C."
- **Follow-up reel next day:** reveal what each choice shows (ownership, de-escalation, escalation judgement). Make clear there is no single "personality" answer.
- **Why:** comments drive reach, and the reveal teaches the format to candidates and buyers at the same time.

### 6. "What a 3 MB test means" (15 s, B-roll + text)

- **Visual:** a low-end Android phone with the data counter.
- **On-screen:** "1 GB of data costs ₦431 *(TechCabal, Aug 2025)*. Our test aims for under 3 MB: about ₦1–2 for the candidate."
- **Close:** "Hiring shouldn't cost the applicant their data."
- **Check** the tariff before posting, because it changes.

## Posting notes

- Post 1 and 3 first. Hold 2 until a pilot is live.
- Platforms: LinkedIn (buyers, investors), Instagram and TikTok (candidates), WhatsApp Status (founder network).
- Add trending audio in-app. The exported files have a silent audio track so every platform accepts them.
- Keep text out of the bottom ~250 px and right ~120 px. The renders already do, but check after any copy edit.
