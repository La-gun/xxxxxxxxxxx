# CLAUDE.md

Strategy workspace for two separate venture ideas. It holds mostly research and memos in Markdown, not an app: there is nothing to build, lint or test. The only code is the reel renderer.

The user is the solo founder of both. If a request could mean either venture, ask which one.

**This repository is public.** Never commit personal details, candidate data, credentials, or the names and terms of private conversations with buyers or partners.

## Venture 1: behavioural assessment (WS-001)

Behavioural job simulations for high-volume frontline hiring, starting in Nigeria. The memos call the founder "the Board".

Status as of the 20 November 2026 documents: the workshop verdict is "can be a venture, not yet fundable", with a proposed 90-day validation sprint. No buyer has been spoken to and nothing has been validated.

The synthesis recommends; the Board decides. Its niche choice, plan and budget are **proposals** until the founder says otherwise. Don't write them up as decisions.

## Venture 2: Africa trade desk

A fee-only service for businesses trading with West Africa. Licensed partners move the money.

Status as of the 18 December 2026 export: no option has been chosen and no customer has been interviewed. The last review suggested narrowing to a "UK-ready" review for West African producers, with supplier verification reports as an add-on, tested on paying customers before any more desk research. That is a suggestion, not a decision. It was waiting on the founder's background, time, budget and goals, and their NAFDAC food-import concept.

The documents were written in stages, so check which one you are using:

1. `Underserved money movement corridors.md`: the first wide scan.
2. `Nigeria trade desk business plan.pdf`: the China importer plan. It assumes a Lagos base, which is out of date; the later work assumes a UK base.
3. `Global corridor gaps from a UK base.md`: the shortlist of gaps A to D.
4. `Trade desk conversation export.txt`: the latest thinking. Its final answer critiques everything above.

Standing rule in all of this work: charge fees only. Never receive, pool or convert client money, and never quote an exchange rate. A lawyer still needs to confirm that this stays outside licensing.

## Where things are

- `workshop/ws-001-venture/`: start with `99-synthesis.md`. `00-brief.md` is the question asked; the other files are one memo per seat (CEO, CFO, CTO, compliance, growth, assessment science), written by sub-agents, not real experts.
- `workshop/strategy-research/reports/`: finished reports for both ventures. `Frontline assessment…` is venture 1; the rest are venture 2.
- `workshop/strategy-research/research_notes/<report title>/`: the sourced notes behind the reports. Some folders are named after a topic, not a report.
- `workshop/strategy-research/charts/`: trade desk charts as images, with a text version in `All charts.txt`.
- `workshop/reels/`: draft short videos for venture 1. Read the rules at the top of `scripts.md` before changing or posting any.

The later frontline assessment report partly disagrees with the synthesis: it supports Nigerian contact centres as the first *validation site*, but not as the first *market*. Mention this when the niche comes up.

## Evidence rules

- Link a source, with its date, for every external fact. Never fill a gap from memory; say it wasn't found.
- Mark unverified claims **[V]** and assumptions **[A]**. The research notes use extra tags, defined at the top of each file. Keep tags when reusing a figure.
- The existing research rests largely on search summaries, not full pages. Check a figure against its primary source before it goes to an investor or buyer.
- When sources conflict, show the range and say why. "None found" is not proof that none exists.
- Legal points are research, not legal advice. Flag them for counsel.

## Proposed red lines (venture 1)

The founder hasn't formally adopted these yet, but follow them in drafts and designs, and raise any conflict. The full list of ten is in `99-synthesis.md`.

- A human makes every hiring decision; no solely automated rejection.
- No live decisions on unvalidated scores.
- An LLM never scores a person, and every score can be replayed exactly.
- No inferring emotion from a face or voice.
- Candidates never pay.
- No claims beyond the evidence: never "bias-free", "AI-proof" or "predicts performance", and never published research results presented as our own.

## Working here

- Keep the two ventures apart: one's assumptions, rules and figures don't carry over to the other.
- Reel copy lives in both `scripts.md` and the `REELS` dict in `render.py`. Edit both, then run `python3 workshop/reels/render.py` (needs Pillow and ffmpeg).
- Write in plain English, lead with the answer, and use tables for comparisons.
- Put new workshops in `workshop/ws-NNN-<topic>/`, with the same brief, memos and synthesis layout.
- Some documents have a PDF copy beside the `.md`. Edit the Markdown, then regenerate the PDF or say that it is out of date.
- Ọjà Lab is a separate product. Treat its repository as read-only, and keep candidate data away from its systems.
