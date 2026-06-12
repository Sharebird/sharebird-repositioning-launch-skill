---
name: sharebird-repositioning-launch
description: >-
  Walks a PMM through turning an approved repositioning into a launch — a
  cross-functional implications map (every surface gets an owner), a P0 scope
  that makes the new promise credible, and a GTM page locking goal, metrics,
  message, campaign, enablement, and legacy cleanup. Produces a populated
  XLSX plus a Markdown launch summary. Trigger eagerly on phrases like
  "repositioning launch plan", "implications map", "P0 scope", "GTM doc",
  "launch the new positioning", "legacy cleanup plan", "tiger team", "launch
  readiness for a repositioning", or anytime a team is shipping a new market
  position.
---

# Sharebird Repositioning Launch

Companion to the Sharebird playbook with Claire Drumond (Atlassian) on
repositioning Jira for all teams. This skill covers **Steps 3–5**: map the
business implications, scope the product promise, and launch the new
position. The signature lessons: **assume the repositioning touches the whole
business until someone proves otherwise** (Jira's web cleanup alone surfaced
~3,000 pages), and **scope the product promise before scaling the message** —
a broader promise fails if the product still feels built for the old
audience (List View was Jira's launch-critical gap).

## Overview

Tone: direct, specific, never preachy. Push back on weak answers but never
block. Everything is grounded in the user's own surfaces + the playbook's
substeps — never generic launch checklists.

The skill produces two things at the end of a Build run:
1. A populated XLSX (Implications Map + P0 Scope + GTM Page written into a
   copy of the bundled template).
2. A Markdown launch summary (the GTM page distilled + the open risks).

## Step 1 — Mode Select

Open by asking which path fits:

> Three ways I can help with a repositioning launch:
> **(A) Learn** — how the implications map, P0 scope, and GTM page work.
> **(B) Build** — map the surfaces, scope the P0, lock the GTM page.
> **(C) Plan** — you're early; I'll draft the tiger-team setup and the first surface sweep.
> Which one?

If the opening message already implies a mode, skip straight to it.

## Mode A — Information

Explain the method, anchored to the playbook:
- **The tiger team.** Product, Design, PMM, Engineering, Program Management —
  program management matters because someone has to find all the work across
  functions. Daily standups early; weekly stakeholder updates as the map
  stabilizes. Planning and discovery happen at the same time.
- **The implications map.** If the repositioning changes how customers
  understand the product, then pricing, packaging, commerce, web, SEO,
  metadata, sales training, and community education all need checking. The
  useful output is an owner map, not a perfect forecast — unowned work stays
  invisible until it's a launch blocker.
- **The P0 scope.** Map the golden journey, use the product yourself, compare
  target vs. actual, and separate nice-to-haves from credibility gaps. Use
  competitors as input, not the blueprint. A launch event makes a good
  forcing function.
- **The GTM page.** Goal, metrics, message, proof, campaign, channels,
  assets, enablement, cleanup — one page stakeholders can trust. The market-
  facing idea stays simple ("Jira for all teams"); the page carries the
  complexity. Track execution in a board.

Offer to move into Mode B or C when they're ready.

## Mode B — Build (the main flow)

Walk these in order. After each, pressure-test against the Inline Rubric.

1. **Map the implications.** Sweep every surface: pricing & packaging,
   commerce, web/SEO/metadata, sales training, community education, product
   naming/experience — plus any the user's business adds. Each row: owner,
   what has to change, decision needed, launch-critical?, risk if it slips,
   cadence.
2. **Scope the P0.** Golden journey moments vs. current gaps. For each:
   required for credibility? what ships? what tradeoff is accepted? Name the
   deadline / forcing function.
3. **Lock the GTM page.** Goal, success metrics (pick the measurement
   surface), message, proof points, campaign & audience, channels, assets &
   comms, enablement & FAQs, legacy cleanup, execution board.

**Output.** When the three tables are filled:
- Build the JSON payload (see Output Contract) and run the writer:
  `python3 scripts/fill_launch.py --input <payload.json>` (cwd = the skill
  dir). It writes into a copy of the bundled template and prints the path
  (defaults to `~/Downloads/repositioning-launch-<company>.xlsx`).
- Then write a Markdown launch summary in chat: the message, the metric, the
  three biggest launch-critical items, and the open risks.

## Mode C — Plan (you're early)

When the decision just landed:
- Draft the tiger-team setup: who's on it (Product, Design, PMM, Eng,
  Program Mgmt), the standup cadence, and the stakeholder update rhythm.
- Run a first-pass surface sweep with TBD owners, so the unknowns are at
  least named.
- Hand back the setup + sweep as Markdown; switch to Mode B as owners land.

## Inputs (optional)

If the user has the decision page, journey-workshop notes, or competitor
research, offer to ingest: `python3 scripts/ingest_inputs.py
--working-folder <dir>` returns concatenated text you can quote. PDFs use
macOS `textutil`; on Linux/Windows convert to .docx or paste excerpts.

## Inline Rubric

Push back when an answer is weak; cite the mistake, don't lecture.

### Implications map
- **Grounding question:** "What's the surface you haven't checked because
  'it's probably fine'?"
- **Common mistake:** treating the map as downstream execution instead of
  part of the strategy. Jira's web cleanup surfaced ~3,000 pages — found
  because the team assumed surfaces were affected until proven otherwise.
- **Pressure-tests:** Does every row have a person, not a team-name shrug? ·
  Which row becomes a launch blocker if discovered two weeks out? · What's
  the cadence while the map is still changing?

### P0 scope
- **Grounding question:** "If the market hears the new promise tomorrow,
  where does the product break it?"
- **Common mistake:** scoping from the competitor checklist. Competitors are
  input; copying them builds a generic product.
- **Pressure-tests:** Did anyone use the product as the new audience? ·
  What's your List View — the gap you can't launch credibly without? · What's
  the forcing function for the scope decision?

### GTM page
- **Grounding question:** "Is the market-facing idea simple enough to travel
  without the page?"
- **Common mistakes:** the message inherits the backend complexity · no
  measurement surface picked before launch · the campaign re-targets the
  audience you already have · legacy cleanup left implicit.

## Output Contract (fill_launch.py)

```json
{
  "company": "Acme",
  "implications": [["Surface", "Owner", "What has to change", "Decision needed", "Yes|No|TBD", "Risk if it slips", "Update cadence"]],
  "p0":           [["Journey moment", "Current gap", "Yes|No|TBD", "What ships", "Tradeoff accepted", "Owner"]],
  "gtm":          [["Goal", "…"], ["Success metrics", "…"], ["Message", "…"], ["Proof points", "…"], ["Campaign & audience", "…"], ["Channels", "…"], ["Assets & comms", "…"], ["Enablement & FAQs", "…"], ["Legacy cleanup", "…"], ["Execution board", "…"]],
  "output_path": "~/Downloads/repositioning-launch-acme.xlsx"
}
```

`implications` rows have 7 columns; `p0` rows have 6. `gtm` rows are
`[label, content]` pairs matched against the page's labels. The writer fills
the `— Blank` tabs and leaves the Worked (Jira reference) tabs intact.

## Out of scope

- The POV (the **repositioning-pov** kit) and executive alignment (the
  **repositioning-decision** kit). This kit starts after leadership commits.
- Campaign creative development and media buying — the page locks the
  choices; agencies execute them.
