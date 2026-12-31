# CLAUDE.md

Strategy workspace for a possible new venture. It holds research and board-style memos in Markdown, not an app: there is nothing to build, lint or test.

**This repository is public.** Never commit personal details, candidate data, credentials, or the names and terms of private conversations with buyers or partners.

## The venture

Behavioural job simulations for high-volume frontline hiring, starting in Nigeria. The user is the solo founder, called "the Board" in the memos.

Status as of the 20 November 2026 documents: the workshop verdict is "can be a venture, not yet fundable", with a proposed 90-day validation sprint. No buyer has been spoken to and nothing has been validated.

The synthesis recommends; the Board decides. Its niche choice, plan and budget are **proposals** until the founder says otherwise. Don't write them up as decisions.

## Where things are

- `workshop/ws-001-venture/`: start with `99-synthesis.md`. `00-brief.md` is the question asked; the other files are one memo per seat (CEO, CFO, CTO, compliance, growth, assessment science), written by sub-agents, not real experts.
- `workshop/strategy-research/reports/`: finished reports.
- `workshop/strategy-research/research_notes/<report title>/`: the sourced notes behind each report.

The later research report partly disagrees with the synthesis: it supports Nigerian contact centres as the first *validation site*, but not as the first *market*. Mention this when the niche comes up.

## Evidence rules

- Link a source, with its date, for every external fact. Never fill a gap from memory; say it wasn't found.
- Mark unverified claims **[V]** and assumptions **[A]**. The research notes use extra tags, defined at the top of each file. Keep tags when reusing a figure.
- The existing market research rests on search summaries, not full pages. Check a figure against its primary source before it goes to an investor or buyer.
- When sources conflict, show the range and say why. "None found" is not proof that none exists.
- Legal points are research, not legal advice. Flag them for counsel.

## Proposed red lines

The founder hasn't formally adopted these yet, but follow them in drafts and designs, and raise any conflict. The full list of ten is in `99-synthesis.md`.

- A human makes every hiring decision; no solely automated rejection.
- No live decisions on unvalidated scores.
- An LLM never scores a person, and every score can be replayed exactly.
- No inferring emotion from a face or voice.
- Candidates never pay.
- No claims beyond the evidence: never "bias-free", "AI-proof" or "predicts performance", and never published research results presented as our own.

## Working here

- Write in plain English, lead with the answer, and use tables for comparisons.
- Put new workshops in `workshop/ws-NNN-<topic>/`, with the same brief, memos and synthesis layout.
- Some documents have a PDF copy beside the `.md`. Edit the Markdown, then regenerate the PDF or say that it is out of date.
- Ọjà Lab is a separate product. Treat its repository as read-only, and keep candidate data away from its systems.
