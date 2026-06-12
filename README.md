# Sharebird — Repositioning Launch (Claude skill)

A Claude Code skill that walks a PMM through **turning an approved repositioning
into a launch**: a cross-functional implications map where every surface gets an
owner, a P0 scope that makes the new promise credible, and a GTM page locking the
goal, metrics, message, campaign, enablement, and legacy cleanup. Produces a
populated XLSX plus a Markdown launch summary.

Companion to the Sharebird playbook with **Claire Drumond (Atlassian)** on
repositioning Jira for all teams — **Steps 3–5**. (Sibling kits cover the Step 1
POV and Step 2 alignment.)

## What it does

Three modes:
- **Learn** — how the method works, anchored to the playbook.
- **Build** — walk the flow with pressure-testing → a filled XLSX + a Markdown
  deliverable.
- **Plan** — you're early; it drafts the plan to get to Build.

The signature lesson: **assume the repositioning touches the whole business** —
pricing, commerce, web, SEO, metadata, sales training, community education — until
someone proves otherwise. And the product promise must be scoped before the
message scales: a broader promise fails if the product still feels built for the
old audience.

## Install

**Marketplace / plugin:**
```
/plugin marketplace add Sharebird/sharebird-repositioning-launch-skill
/plugin install sharebird-repositioning-launch
```

**Local (symlink for development):**
```
make install        # links skills/sharebird-repositioning-launch into ~/.claude/skills/
```

Then start a fresh Claude session and say e.g. *"help me plan the repositioning launch"* or *"build the implications map for our new positioning."*

## Build & test

```
make validate     # checks plugin.json + required files
make smoke        # runs fill_launch.py with a sample payload
make ingest-smoke # runs ingest_inputs.py against fixtures
make plugin       # builds dist/sharebird-repositioning-launch-v<version>.zip
```

## Layout

```
.claude-plugin/{plugin.json, marketplace.json}
skills/sharebird-repositioning-launch/
  SKILL.md                      # the instructions (Learn / Build / Plan modes + rubric)
  references/rubric.md          # long-form pressure-test rubric
  scripts/fill_launch.py    # JSON payload -> populated XLSX
  scripts/ingest_inputs.py      # optional: pull text from notes/transcripts
  templates/repositioning-launch.xlsx
examples/payload.json
scripts/smoke_*.py
```

## Requirements

- `python3` + `openpyxl` (for the XLSX writer).
- PDF ingestion uses macOS `textutil`; on Linux/Windows convert PDFs to `.docx`
  or paste excerpts.

## License

MIT.
