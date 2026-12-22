# Review: pdf-design

## Entry

- Name: pdf-design
- Status: active
- Upstream: https://github.com/Georgi45/pdf-design
- Author: Georgi Zagoruyko (GitHub Georgi45)
- License: MIT; the ten bundled font families are under the SIL Open Font License
- Commit: a4d5444997a1912c13927a3bc08e5f133b29ba94
- Upstream version: 1.2.0
- Kind: plugin
- Eligibility: upstream ships its own `.claude-plugin/marketplace.json` and an installable skill folder with `SKILL.md`; it has no `plugin.json`, so our manifest entry declares the skill (`strict: false`)
- Source: github
- Reviewed on: 2026-12-22
- Reviewer: Claude Code session for Kamil (FrameCore Works)
- Owner approval: yes from Kamil on 2026-12-22, decision card "Dodać do Toolboxa narzędzie do projektowanych PDF-ów?", option "Dodaj z wyjątkiem". The card named the exception: optional steps that download Google fonts or read a brand site present themselves as Chrome.

## What it is

One skill, `pdf-design`, that designs a PDF as fixed HTML pages (offers, reports, one-pagers, 16:9 decks), prints it through a local browser and checks an image of every page. Six themes, ten bundled font families with Latin Extended (Polish letters), three Node scripts without dependencies.

## Improvement evidence

| Affected FrameCore repository / task | Concrete improvement | Verification and limitations |
| --- | --- | --- |
| Creative Studio, client offers and summaries as PDF | The catalog had no tool for this: a 1.21.0 trial asking for a client offer as PDF ended with the catalog admitting the gap. With the entry, one request gave a designed four-page A4 offer | One Opus 5.6 job on 2026-12-22 with a fictional Polish brief: four pages, Polish letters correct, all prices, dates and quantities as in the brief, no added facts, every page viewed. One job is a small sample; no comparison without the skill was run |

## Files reviewed

`SKILL.md`, `scripts/print.mjs`, `scripts/fonts.mjs`, `scripts/brand.mjs` in full before running; the file tree, marketplace manifest and licences.

## What it installs and writes

- Install: the repository (6.5 MB) in the plugin cache.
- `print.mjs`: `<name>.pdf` and `<name>-review/` (page images, `_printed.html`, `qa.json`) next to the HTML. An existing `<name>-review/` is deleted first. A temporary browser profile is removed afterwards.
- `fonts.mjs`: font files, CSS and licence in the skill's own `assets/fonts/` in the plugin cache.
- `brand.mjs`: a theme CSS and a preview HTML.

## Hooks

None. No MCP servers or commands.

## Network traffic

- `print.mjs`: starts the browser on 127.0.0.1; nothing external except what the user's own HTML refers to.
- `fonts.mjs`: `fonts.googleapis.com`, its font host and `raw.githubusercontent.com/google/fonts` for the licence.
- `brand.mjs`: a site address the user gives and up to six of its stylesheets.
- The Google Fonts and brand-site requests use a Chrome-like user agent. This is the approved exception.

## Changes to prompts or tool results

None beyond the skill's own instructions.

## Data sent outside

No document content. A font name goes to Google; a brand site sees an ordinary page request.

## Requirements

Node 22 or newer; Chrome, Chromium, Edge or Brave.

## Install tests

- Claude Code (isolated CLAUDE_CONFIG_DIR, 2026-12-22, pin a4d5444): PASS: install, skill load and one full job.
- claude.ai: NOT_RUN
- Cowork: NOT_RUN

## Risks

1. The user-agent exception above. In the trial Claude downloaded a Google font without asking first, so treat that step as likely, not rare.
2. Re-printing deletes the matching `-review` folder; do not keep your own files there.
3. The browser runs without its sandbox only when started as root on Linux.
4. New repository with a short history; recheck the scripts at every update.

## Verdict

Accept with one bounded exception (user agent in `fonts.mjs` and `brand.mjs`).

## History

- 2026-12-22: added at a4d5444 (1.2.0) in Toolbox 1.22.0.
