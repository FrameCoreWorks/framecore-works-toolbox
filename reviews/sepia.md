# Review: sepia

## Entry

- Name: sepia
- Status: active
- Upstream: https://github.com/Nanako0129/sepia
- Author: GitHub owner `Nanako0129`
- License: MIT
- Commit: c2d7c3d47bd5e4ab6bde0bcf78edd8a02526ef37
- Upstream version: 0.14.0
- Kind: plugin
- Eligibility: upstream ships `.claude-plugin/plugin.json` and its own marketplace
- Source: github
- Reviewed on: 2026-12-22 (first review 2026-10-26)
- Reviewer: Claude Code session for Kamil (FrameCore Works)
- Owner approval: not required (no hooks, no external services of its own); covered anyway by: yes from Kamil on 2026-10-26: "wprowadź wszystko" for the researched shortlist

GitHub metadata at review time: 3489 stars, created 2026-08-28, last commit 2026-10-15.

## What it is

Six writing skills that remove AI patterns from prose: narrative-architecture repair for fiction and venue-matched rules for professional text.

## Improvement evidence

| Affected FrameCore repository / task | Concrete improvement | Verification and limitations |
| --- | --- | --- |
| Creative Studio, second pass on scripts and client copy | A rewrite may no longer add doubts, verdicts or commitments that the source does not contain, and quoted material is protected; incident write-ups are routed to their own rules | Rules read in the diff `fb06be7..c2d7c3d`. One headless trial per version (Claude Code, Opus 5.6, a short Polish client text with a quote and four facts): both kept the quote and the facts, so the trial shows the update works, not that it writes better |

## Files reviewed

Manifests (`.claude-plugin/`), README, `hooks/hooks.json` and `.mcp.json` where present, the main SKILL.md files, and a scan of all `.js`, `.mjs`, `.cjs`, `.ts`, `.py` and `.sh` files for URLs, API-key variables, install commands and home-directory writes. Repo cloned as data at the pinned commit; nothing was run. A full line-by-line code review was NOT_RUN.

Update 2026-12-22: the full diff `fb06be7..c2d7c3d` (37 files, +440/-101): text rules, one Python checker for persona files and its test. No hooks, network or install commands added.

## What it installs and writes

- Install: the whole repo is copied into the plugin cache.
- Nothing outside the edited text.

## Hooks

None.

## Network traffic

None found.

## Changes to prompts or tool results

None beyond the plugin's own skill instructions, agents or MCP tools when used.

## Data sent outside

Nothing.

## Requirements

None.

## Install tests

- Claude Code (isolated CLAUDE_CONFIG_DIR, 2026-12-22, pin c2d7c3d): PASS: install succeeded and the recorded gitCommitSha equals the pin. One headless trial with Opus 5.6 used the skill.
- Claude Code (isolated CLAUDE_CONFIG_DIR): PASS (Claude Code, 2026-10-26): marketplace add and `claude plugin install` succeeded; `installed_plugins.json` gitCommitSha equals the pinned commit; `claude plugin details` lists the components described above. Using the plugin was NOT_RUN. Temporary config dir deleted.
- claude.ai / Cowork (Customize > Plugins): NOT_RUN until the owner reports the result

## Risks

1. Overlaps with the Humanizer skill in the FrameCore Creative Studio.

## Verdict

Accept: Removes AI patterns from fiction and professional prose without changing what it says.

## History

- 2026-12-22: updated fb06be7 (0.12.4) to c2d7c3d (0.14.0, last commit 2026-12-06) in Toolbox 1.21.0.
- 2026-10-26: added at fb06be7 (version 0.12.4) from the researched shortlist.
