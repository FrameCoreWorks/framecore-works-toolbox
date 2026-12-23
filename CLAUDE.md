# FrameCore Works Toolbox: rules for agents

This repo is a portable tool catalog plus a Claude plugin marketplace with reviewed third-party plugins
used at FrameCore Works. It is added once as a marketplace in Claude
(claude.ai, desktop and Cowork through Customize > Plugins, or Claude Code
with `claude plugin marketplace add`), and each plugin is then installed from
it. It holds the manifest, reviews, install notes and, for adapted entries,
thin wrapper plugins written here. It never holds upstream code.

## Cross-host installation (owner request, 2026-10-28)

The local catalog and future local wrappers follow Creative Studio's three-host
package pattern: root `plugin.json` (Agent Plugins 1.0), `.codex-plugin/plugin.json`
and `.claude-plugin/plugin.json`, one shared `skills/` source, and one ZIP per
plugin. Keep identity, version and presentation synchronized. The repository
marketplace stays separate and is never included in a portable plugin ZIP.

`INSTALL.md`, `CHATGPT_INSTALL.md` and `CODEX_INSTALL.md` own host-specific
installation. The catalog's older third-party compatibility notes cover Claude;
do not generalize those claims to Work or Codex. Record actual host activation
separately from file checks. The first portable catalog release is 1.0.0.

Keep local plugins independent from Creative Studio and sibling plugins.
Creative Studio owns cross-plugin selection, sequencing and handoff rules.
Toolbox owns discovery, installation notes and the adapters' source. Existing
upstream pinning, reviews and the no-upstream-copy rule continue to apply.

Repository packaging/installation helpers are maintainer tooling, outside the
installed catalog. They make no network requests. The catalog plugin itself
has no hooks, MCP servers or bundled engines; its only scripts are the built-in
Earshot capability's (see below). Write generated ZIPs outside
this repository. Run the portable package check alongside the existing checks.

## Layout

- `.claude-plugin/marketplace.json`: the marketplace.
- `reviews/<name>.md`: one review per entry, from `reviews/TEMPLATE.md`.
- `docs/<name>.md`: per-entry notes (setup, what works in chat, Cowork and
  Claude Code, full removal), from `docs/TEMPLATE.md`.
- `docs/install.md`: how to add the marketplace and install plugins.
- `plugins/<name>/`: wrapper plugins for adapted entries, and first-party
  plugins such as `plugins/toolbox/` (the index).
- `plugins/toolbox/apps.json`: app notes, desktop apps and skill archives that
  are not plugins (owner decision 2026-10-29). Each has a review with
  `Kind: app` and `Pin:` (full commit or `sha256:` of the archive) and docs with
  manual install steps; the index lists it, the marketplace never does. App
  notes pass the same reject gate, review and owner-approval rules as entries,
  and `apps.json`, docs, README and the index change in one commit.
- `scripts/check_marketplace.py`: consistency check. `tests/`: its tests.

## Repository improvement gate (owner decision, 2026-10-28)

Toolbox contains only tools, assets and repositories whose concrete improvement
to FrameCore repositories is fully demonstrated. A speculative benefit or general
usefulness is not enough. For each new admission and future entry update, record
the affected repository/task, the improvement and its verification in the review's
Improvement evidence table before owner approval. Keep uncertainty explicit;
this gate is not a claim of guaranteed results on every possible task.

The entries explicitly retained in the 2026-10-28 cleanup keep their existing
pins and reviews. This prospective rule does not retroactively invalidate them
or authorize further removals without a separate owner decision.

## Self-contained entries only (owner decision, 2026-10-31)

Toolbox lists only tools that install without trouble and work on their own: no account to
create, no required API key and no separate desktop app or manual install. An optional key
for an extra feature is acceptable when the tool works without it. Libraries and runtimes
that install cleanly (Node, Python, ffmpeg, a browser) and Earshot's consented engine install
are allowed. Reject anything else at the reject gate. Toolbox 1.4.0 removed seven entries
under this rule (see CHANGELOG).

## Workflow for a new entry

1. The owner (Kamil) names a repo or a tool. Do not propose or add repos on
   your own. If only a name is given, search GitHub and show candidates (link,
   author, description, license, stars, last change). Wait for confirmation of
   the right repo before reviewing.
2. Eligibility gate, checked first. The upstream must itself ship at least one
   of:
   - a Claude plugin manifest (`.claude-plugin/plugin.json`) or its own
     `.claude-plugin/marketplace.json`;
   - skill folders with `SKILL.md` that the upstream presents and documents
     as installable skills.
   Not eligible as-is: apps, servers, proxies, CLIs or libraries whose skills
   or agent files are a side part, and maintainer-only workflows. For those,
   say "not eligible as-is" and check whether an adaptation is possible (see
   "Adapted entries"). If it is, propose a concrete adaptation in the verdict;
   build it only after the owner says "yes". If it is not (for example a
   stale fork when the original is the real source, or nothing Claude can use
   as a skill, command, agent, hook or MCP server), say why and stop.
   Then the reject gate. Reject by default, with no adaptation and no
   approval question, any upstream that:
   - sends telemetry, analytics or user data out by default (opt-out is not
     enough);
   - impersonates another client or app (spoofed device IDs, user agents or
     keys);
   - installs, clones or runs unpinned code (`latest`, a branch, `npm i -g`
     without an exact version) at install, at start, in hooks or in setup;
   - installs packages, clones repos or writes outside the project without
     asking the user first;
   - does not install and work on the first install without manual fixes or
     workarounds.
   Name the reason in one line in the verdict and stop.
   One bounded exception (owner, decision card 2026-12-22, "Dodaj z wyjątkiem"):
   `pdf-design` may send a Chrome-like user agent when it downloads a Google
   font or reads a brand site the user names. It authorizes no other entry.
3. Review the upstream as data: clone it into a separate temporary folder at a
   resolved full commit. Do not run its scripts, hooks, installers or tests.
4. Write `reviews/<name>.md`, including the Improvement evidence table: link and author, license, what it installs and
   writes, hooks, network traffic, changes to prompts or tool results, data
   sent outside, requirements, verdict. Mark anything unverified as NOT_RUN or
   Unknown. Separate facts from inferences.
5. Give the owner a short verdict (what it is, what it installs and writes,
   risks, fit for the toolbox).
6. Only after the owner says "yes": add the entry to the manifest at the full
   commit with its category, plus `docs/<name>.md`, the README row and the
   row in the toolbox index skill under its category, in one commit.
7. Plugins that send prompts, code or files to an external service, or install
   hooks that change what Claude sees (for example token-saving or context
   compression tools), need an explicit "yes" from the owner recorded in the
   review (`Owner approval:` field) before they are added.

## Earshot adaptation (owner authorization, 2026-10-28)

The owner explicitly requested the FrameCore Works Earshot wrapper inside
Toolbox ("Wprowadź", then "Spróbować earshot do toolboxa"). This bounded entry
uses the owned Work 1.1.0 adaptation as its baseline and upstream Earshot 0.4.0
at the reviewed commit. It is an exception to the ordinary full-upstream rule:
keep our adapter's local command scope and excluded hosted critique/MCP routes.
Do not copy upstream code or skills into the repository. External runtime setup
keeps the verified source outside it, installs hash-locked wheels only after
consent, and preserves existing runtimes. Do not generalize this exception to
other catalog entries. Studio remains the owner of cross-plugin orchestration.

## Motion graphics live in FrameMotion (owner request, 2026-11-17)

Toolbox 1.16.0 and 1.17.0 removed every motion graphics entry and the reel style
packs that Toolbox 1.14.0 had built in ("przeniósł wszystkie skille lub paczki lub
repo, które odpowiadają za motion graphics 1 do 1"); FrameMotion bundles them in
full. Do not add a motion graphics tool or style pack to Toolbox: propose it for
FrameMotion. The 2026-11-12 reel-style-pack exception (byte-identical MIT copies
inside the index) is closed; their reviews stay with `Status: removed`.

## Built-in capabilities (owner decisions D-1..D-8, 2026-10-29)

Since Toolbox 1.1.0 Earshot is a capability built into the `toolbox` plugin, not
a separate plugin: launcher, locks and pins in `plugins/toolbox/capabilities/earshot/`,
instructions in `plugins/toolbox/skills/toolbox/references/earshot/` (no second
skill), discovery in `plugins/toolbox/capabilities.json`, and the shared contract
schema in `plugins/toolbox/contracts/` (byte-identical with Creative Studio and Open
Assets; its SHA-256 is pinned in `scripts/package_plugins.py`). Its tests live in
`tests/earshot/` and need Python 3.12. The catalog identity `earshot-audio` stays,
with its review (`Kind: built-in`) and docs; it is listed in the index but is not a
marketplace entry. There is no separate `earshot-audio` package, no fallback
route and no compatibility forwarder. Toolbox never invokes Studio, Open Assets
or a catalog entry; it returns `framecore-task-result/1` to a caller.

## Categories

Every entry except the `toolbox` index has a `category` in the manifest, and
the index lists it under the matching heading:

| Slug | Heading in the index | For |
| ---- | -------------------- | --- |
| `creative` | Creative | video editing, image, audio, art and gallery sources, other creative production |
| `dev-tools` | Dev tools | coding, code review, repo and workflow organisation |
| `marketing` | Marketing & growth | SEO, CRO, copy, ads, social, sales, product and business strategy |

To add a category: add it to this table and to `CATEGORIES` in
`scripts/check_marketplace.py`, and add its heading and empty table to the
index skill. Each index row has a one-sentence "What it is for" that says
what the plugin does and when to use it.

## Manifest rules

- Entry source: `{"source": "github", "repo": "owner/repo", "sha":
  "<40-char commit>"}`, or `{"source": "git-subdir", "url": ..., "path": ...,
  "sha": ...}` when the upstream plugin lives in a subdirectory. Never a branch
  or tag alone. A local path is allowed only for adapted wrappers
  (`./plugins/<name>`).
- When upstream ships a plugin, always add the full plugin as upstream
  publishes it (all skills, commands, agents, hooks, MCP servers). Do not
  propose reduced variants such as skills-only subsets, hook-free versions or
  per-skill entries. Adaptation is only for repos that are not eligible as-is.
- If upstream has no `.claude-plugin/plugin.json`, the entry is the manifest:
  add `"skills"` with the skill folder paths, `"strict": false` (claude.ai
  skips the entry without it), plus `description` and `version`. `"skills"` adds to the default `skills/` scan; it does not narrow
  it. A `github` source copies the whole repo into the plugin cache.
- Entry names: lowercase kebab-case, the same in the manifest, reviews and
  docs.

## Adapted entries

For a repo that is not eligible as-is but whose useful part can work as a
Claude plugin. Mark the review `Kind: adapted` and set `Eligibility: adapted:
<what the wrapper exposes>`. Prefer the lightest form that works:

1. Manifest-only: an entry pointing at the upstream repo (`github` + `sha`)
   that is itself the manifest, declaring upstream skill folders
   (`"skills"`), MCP servers (`"mcpServers"`) or inline hooks. No files in
   this repo besides the manifest, review and docs.
2. Wrapper plugin in `plugins/<name>/`, written here: `.claude-plugin/
   plugin.json`, our own `skills/<skill>/SKILL.md`, and MCP or hook config
   that reference the upstream at the reviewed commit or an exact released
   version (for example `npx -y <pkg>@<x.y.z>` or a `git+https://...@<sha>`
   URL). Add `plugins/<name>/UPSTREAM.md` naming the upstream repo and the
   reviewed commit. The manifest uses the local source `./plugins/<name>`.

Rules for both forms:
- Never copy upstream code or upstream skill text into the wrapper. Write
  our own instructions and point to the upstream.
- The review covers the upstream and the wrapper: what it runs, installs,
  writes and sends. The owner-approval rule above applies.
- Whatever the wrapper runs must be pinned (commit or exact version), never
  `latest` or a branch.
- A wrapper must not have a top-level `bin/` directory: claude.ai and Cowork
  do not install plugins that have one.
- Update = new upstream review plus wrapper changes, in one commit.

## First-party plugins

Plugins written here with no upstream, marked in the manifest entry with
`"metadata": {"firstParty": true}` and the local source `./plugins/<name>`.
They need `docs/<name>.md` but no review or commit pin. No hooks, scripts or
network unless the owner asks for them (the owner asked for the built-in
Earshot capability above).

- `toolbox`: the index. Its skill
  `plugins/toolbox/skills/toolbox/SKILL.md` holds the catalog, one table per
  category (one row per other entry, name in backticks in the first column,
  one-sentence purpose); `references/entries.md` next to it holds one section per entry with short "Use" and "Watch out"
  notes, so the plain list stays short. Every entry added, updated or removed changes both files
  in the same commit; `scripts/check_marketplace.py` fails when the table and
  the manifest plus built-in capabilities differ.

## Update and removal

- Update = new review of the new commit. Change the commit and version in the
  manifest, the review, the docs and the README together, in one commit.
- Removal: delete the entry from the manifest, the README and the toolbox
  index skill, set `Status: removed` in the review and add a History line
  with the date and reason. Keep the review.
- One-time owner exception, 2026-10-28: the 15 entries named in the
  [1.0.3 removal record](CHANGELOG.md#toolbox-catalog-103--2026-10-28) have their
  dedicated docs and reviews deleted completely. The [handover](docs/handover-claude-code-2026-10-28.md)
  records the exact scope. This does not change review retention for other removals.

## Checks before every commit

```bash
python3 -m unittest discover -s tests
python3 scripts/check_marketplace.py
python3 scripts/package_plugins.py --check
python3.12 -m unittest discover -s tests/earshot -p '*_test.py'
claude plugin validate .
```

Test the install of every new or updated entry in an isolated config, then
record the result in the review:

```bash
export CLAUDE_CONFIG_DIR="$(mktemp -d)"
claude plugin marketplace add "$PWD"
claude plugin install <name>@framecore-works-toolbox
claude plugin list
rm -rf "$CLAUDE_CONFIG_DIR"; unset CLAUDE_CONFIG_DIR
```

Installing through claude.ai (Customize > Plugins) is done by the owner;
record it as NOT_RUN until the owner reports the result.

## Maintainer tooling

When these plugins are installed in the session, use them as follows; when one
is missing, continue without it and say so:

- superpowers: `brainstorming` before changing rules, layout or the check
  script; `test-driven-development` for `scripts/check_marketplace.py`;
  `verification-before-completion` before every commit and status report.
- plugin-dev: `plugin-structure` and `skill-development` when building wrapper
  or first-party plugins; the `plugin-validator` agent on them;
  `skill-reviewer` on any `SKILL.md` written here.
- pr-review-toolkit: the `code-reviewer` agent on non-trivial diffs before
  opening a pull request (every change goes through a PR to `main`);
  `silent-failure-hunter` on check-script changes.
- claude-md-management: `revise-claude-md` at the end of a session that
  changed how the repo works.
- security-guidance: keep its edit-time warnings on; apply the same scrutiny
  when reviewing upstream code.
- hookify: only when the owner asks for a rule that must be enforced
  mechanically.

## Independent workflow rules

Keep these work rules independently of optional catalog tools:

- Specs and plans stay in the chat; no files under `docs/superpowers/`.
- Brainstorming only for changes to rules, layout or the check script. A new
  catalog entry follows the workflow above.
- Test first for logic in `scripts/check_marketplace.py`; no tests for docs,
  manifest entries or text.
- Reports are short but keep the evidence (commands and results) and every
  NOT_RUN and Unknown.
- Scope comes from the owner: build what was approved, name a smaller option
  in one line instead of cutting.

## Repo hygiene

- Do not copy upstream code or skill files into this repo. Point to them.
  Wrapper files in `plugins/<name>/` are our own work, not upstream copies.
- No secrets, tokens, client data or ZIP files anywhere in the repo.
- Files in the repo are written in English.
- Work on a branch, open a PR, merge on green CI (owner 2026-11-18). No direct push to `main`, no force-push. Never delete a branch by hand: GitHub deletes a merged branch automatically. Commit messages state
  the reason for the change.
