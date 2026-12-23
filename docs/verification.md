# Portable catalog verification

## Toolbox 1.25.0, one role of a team — 2026-12-23

- Unit, marketplace, package and Earshot tests and `claude plugin validate`: PASS.
- NOT_RUN: a real team run, claude.ai, Cowork, Codex and ChatGPT.

## Toolbox 1.24.0, project passport — 2026-12-23

- Unit, marketplace, package and Earshot tests and `claude plugin validate`: PASS.
- One headless Opus 5.6 run in a sample project with a passport: the plan for a title sound used the direction "close and
  dry" and kept the first line of every verse free. No sound was made.
- NOT_RUN: claude.ai, Cowork, Codex and ChatGPT.
- Two headless runs of 1.23.0 with Opus 5.6: `toolbox` gave the right list; a question about `pdf-design` looked for
  its notes in `references/entries.md`, but the run's permissions blocked the read of a local folder, and it said so.

## Toolbox 1.23.0, shorter index and new README — 2026-12-23

Baseline: GitHub `main` at `b92fb81`, Claude Code cloud container.

- Unit, marketplace, package and Earshot tests and `claude plugin validate`: PASS. Isolated install of `toolbox` from
  this repository: PASS, `references/entries.md` present.
- NOT_RUN: a fresh conversation with 1.23.0, claude.ai, Cowork, Codex and ChatGPT.

## Toolbox 1.22.1, filelock — 2026-12-22

- Unit, marketplace, package and Earshot tests run on the branch; CI on the pull request.
- `filelock` 4.7.0 downloads with the recorded hashes. A full engine install was NOT_RUN.

## Toolbox 1.22.0, pdf-design — 2026-12-22

Baseline: GitHub `main` at `98f64fe`, Claude Code cloud container (Linux, Node 22, Google Chrome).

- Isolated install from this repository: PASS; the skill loaded as `pdf-design:pdf-design`.
- One headless Opus 5.6 job, account plugins switched off: a fictional Polish client offer, A4, four pages. The PDF has
  four A4 pages, embedded fonts, correct Polish letters and selectable text; every price, date and quantity matches the
  brief and no facts were added. All pages were viewed. 17 turns, about 2 minutes.
- In that job Claude downloaded one Google font without asking, into the plugin cache, and kept its HTML source in a
  folder next to the working folder.
- NOT_RUN: `brand.mjs`, 16:9 decks, the six bundled themes as shipped, macOS, claude.ai, Cowork, Codex and ChatGPT Work.

## Toolbox 1.21.0, entry updates and Opus 5.6 trials — 2026-12-22

Baseline: GitHub `main` at `25dec74`, Claude Code cloud container.

- Seven headless trials of 1.20.0 with Opus 5.6, account plugins switched off: bare menu, one category, a need ("24 fps,
  slow motion"), one entry's details, a loudness check of a file, picking two entries from a phone, and a need the catalog
  does not cover (client offer as PDF). All seven answers were right: the menu matched the catalog, the gap was admitted,
  the loudness reading came from a real measurement. The sound map called a pure 440 Hz test tone music; the
  answer noticed. In the pick trial the install itself was blocked by the trial's permissions, and the answer said so.
- `sepia` old and new pin on one Polish text: both kept the quote and all facts.
- Isolated install of `toolbox`, `hallmark` and `sepia` from this repository: PASS, both entries recorded at the new pins.
- NOT_RUN: upstream tests and scripts, using hallmark, claude.ai, Cowork, Codex and ChatGPT Work.

## Toolbox 1.20.0, Earshot sound map — 2026-12-22

Baseline: GitHub `main` at `90f28df`, Claude Code cloud container (Linux, Python 3.12, ffmpeg). Recordings were
public-domain or openly licensed files kept outside the repository.

- Speech and music per block, 5-fold by source: speech 93% right (96.5% where the map is sure), music 85.5% (93%).
  Music 18 dB under a voice was found in only about 40% of blocks.
- 41 recordings the weights were not fitted on: 12 of 12 audiobooks read as voice, 24 of 24 songs contain music. Songs
  with singing often read as voice over music. The music rules for faults were adjusted after seeing this set, so its
  "no false noise, hum or rumble in songs" is not an independent result. Five "noise" files have uncertain labels.
- Faults added on purpose: strong clipping (+8 and +14 dB) 24 of 24, noise 18 of 18, dropouts 23 of 24 with none
  reported on 16 clean voices, strong echo 6 of 6 (times over 1 s are underestimated). Hum 25 dB under full scale was
  found in 6 of 6, at -35 dB 4 of 6, at -45 dB 1 of 6.
- Noise repair on two noisy voices: speech-to-noise distance 13 to 30 dB and 21 to 38 dB, voice level within 0.4 dB.
  On a third recording with unsteady noise it gained under 2 dB, which is why the advice says to map the repaired file.
- Hits: 97 to 100% of generated beats within 20 ms. Speed: about 5 to 10 s per minute of audio.
- NOT_RUN: macOS, listening by a person, a client film, claude.ai, Cowork, Codex and ChatGPT Work.

## Toolbox 1.18.2, rife-interpolate 1.1.1 Mac run — 2026-11-27

Owner's Mac mini (Apple Silicon, Metal through MoltenVK), through the owner's render queue, launcher `install --yes`
(release 20250112, SHA-256 matched, rife-v4.26 and rife-v4.6, 46 MB kept). The first run stopped at the frame extract:
the Mac's ffmpeg rejected `-vsync 0`; fixed in 1.1.1 (`-fps_mode passthrough`) and re-run with the fixed launcher: PASS.
576x576 screen recording, 30 to 60 fps, 120 frames: rife-v4.26 4 s, rife-v4.6 1 s, sound copied, strips clean.
Ground-truth test: 2 s of a 1080x1920 60 fps render, every other frame dropped (30 fps), brought back to 60 fps and
compared with the real frames (PSNR over 118 frames): RIFE v4.26 41.6 dB in 10 s, ffmpeg `minterpolate` (mci, aobmc)
37.6 dB in 8 s; strips of truth / RIFE / minterpolate looked at, RIFE in-between frames match the truth, text intact.
Repository checks: unit tests, `check_marketplace.py`, `package_plugins.py --check`, `claude plugin validate`.
Not tested in claude.ai, Cowork, Codex or ChatGPT Work.

## Toolbox 1.18.1, rife-interpolate 1.1.0 cloud path — 2026-11-27

Baseline: GitHub `main` at `cefba99`. Source checks PASS in a Claude Code cloud container: repository tests
(including the new launcher checks), marketplace check (13 entries), portable package checks for `toolbox` 1.18.1 and
`rife-interpolate` 1.1.0, `claude plugin validate` of the repository and the wrapper. Real run (Linux x86_64, 4 cores,
Mesa 25.2.8 llvmpipe after `apt-get install -y mesa-vulkan-drivers libvulkan1`): launcher `run --fps 60 --max-height 960`
on a 0.5 s 1080x1920 24 fps clip with sound gave 30 frames at 60 fps with the sound copied and clean in-between frames
on the strip; rife-v4.26 about 1.9 s and rife-v4.6 about 1.4 s per output frame at 540x960. The release's `-g -1` CPU
path wrote garbage frames (PSNR about 3 dB) and is not used. Mac GPU run: NOT_RUN. Not tested in claude.ai, Cowork,
Codex or ChatGPT Work.

## Toolbox 1.18.0, rife-interpolate — 2026-11-27

Baseline: GitHub `main` at `48560e9`. Source checks PASS in a Claude Code cloud container: 80 repository tests
(including `test_rife_launcher.py`), Earshot tests on Python 3.12 (2 skipped), marketplace check (13 entries),
portable package checks for `toolbox` 1.18.0 and `rife-interpolate` 1.0.0 and `claude plugin validate` of the
repository and the wrapper. Isolated Claude config (Claude Code 2.1.332): marketplace add and install of
`rife-interpolate` and `toolbox` PASS, listed 1.0.0 and 1.18.0. Launcher `install --yes` in the cloud (Linux x86_64):
PASS, SHA-256 matched, rife-v4.26 and rife-v4.6 kept (32 MB). Running the fork binary in the cloud: NOT_RUN (blocked by
the session's safety check). Mac run: NOT_RUN at merge time. Not tested in claude.ai, Cowork, Codex or ChatGPT Work.

## Toolbox 1.17.0, motion entries and reel style packs moved to FrameMotion — 2026-11-17

Baseline: GitHub `main` at `9dd7f8b`. Source checks PASS in a Claude Code cloud container: 76 repository tests,
Earshot tests on Python 3.12 (2 skipped), marketplace check (12 entries), portable package check for `toolbox`
1.17.0 and `claude plugin validate .`. Isolated Claude config: marketplace add and
`claude plugin install toolbox@framecore-works-toolbox` PASS, listed 1.17.0. Not tested in claude.ai, Cowork, Codex
or ChatGPT Work (owner rule 2026-11-16: Claude sandbox only).

## Toolbox 1.16.0, engines that FrameMotion bundles removed — 2026-11-17

Baseline: GitHub `main` at `1e82404`. Source checks PASS in a Claude Code cloud container: 76 repository tests,
Earshot tests on Python 3.12 (74, 2 skipped), marketplace check (18 entries), portable package check for `toolbox`
1.16.0 and `claude plugin validate .`. Isolated Claude config (Claude Code 2.1.326): marketplace add and
`claude plugin install toolbox@framecore-works-toolbox` PASS, listed 1.16.0. Not tested in claude.ai, Cowork, Codex
or ChatGPT Work (owner rule 2026-11-16: Claude sandbox only).

## Toolbox 1.15.1, catalog welcome — 2026-11-14

Baseline: GitHub `main` at `97570b7`. Source checks PASS in a Claude Code cloud container: 76 repository tests
(including `test_welcome.py`), Earshot tests on Python 3.12 (2 skipped), marketplace check (29 entries), portable
package check for `toolbox` 1.15.1 and `claude plugin validate .`. Isolated Claude config (Claude Code 2.1.325):
marketplace add and `claude plugin install toolbox@framecore-works-toolbox` PASS, listed 1.15.1. The welcome as
answered in claude.ai, Cowork, Codex and ChatGPT Work: NOT_RUN.

## Toolbox 1.15.0, rea-video — 2026-11-13

Baseline: GitHub `main` at `4e2f06f`. Source checks PASS: 73 repository tests, Earshot tests on Python 3.12
(74, 2 skipped), marketplace check (29 entries), portable package checks for `toolbox` 1.15.0 and `rea-video` 1.0.0,
`claude plugin validate .` and `claude plugin validate plugins/rea-video`. Isolated Claude config (Claude Code
2.1.323): marketplace add and `claude plugin install rea-video@framecore-works-toolbox` PASS, listed 1.0.0 enabled
(cache 48 KB); a headless `claude -p` session listed `rea-video:rea-video`. The wrapper's install procedure (sparse
clone at the pinned commit, Python 3.13 venv, constrained wheel install) PASS in the Linux cloud sandbox, with
`pip freeze` equal to the constraints list plus the package. A video analysis, model downloads, the Mac install,
claude.ai, Cowork, Codex and ChatGPT Work: NOT_RUN.

## Toolbox 1.14.0, reel style packs — 2026-11-12

Baseline: GitHub `main` at `298e957`. Source checks PASS: 73 repository tests, Earshot tests on Python 3.12 (74, 2 skipped), marketplace check (28 entries), portable package check for `toolbox` 1.14.0, `claude plugin validate .`. Every copied file compared by SHA-256 with the upstream clone at its pinned commit (only rename: `SKILL.md` to `SKILL.source.md`): PASS. Isolated Claude config: marketplace add and `claude plugin install toolbox@framecore-works-toolbox` PASS, listed 1.14.0, all four packs present in the installed copy. Test reel: an 8 s 9:16 composition built from `claude-video-styles` swiss-grid `STYLE.md` and the copied `studio.js`, rendered with `hyperframes@0.8.34` (240 frames, 14.8 s), frames checked every 0.5 s (text readable, in the safe area, holds over 1 s): PASS. Engine renders of `animation-skills-styles`: NOT_RUN (the cloud session blocked running downloaded upstream code). varg and iart preset renders, claude.ai, Cowork, Codex and ChatGPT Work: NOT_RUN.

## Toolbox 1.13.0, taste-skill 2.5.1 — 2026-11-11

Baseline: GitHub `main` at `adc8094`. Source checks: see the commit (unit tests, marketplace check, portable package check, Earshot tests, `claude plugin validate .`). Isolated Claude config (Claude Code 2.1.318): marketplace add and `claude plugin install taste-skill@framecore-works-toolbox` PASS, listed 2.5.1 enabled (cache 40 MB). The Stop hook, a headless session, claude.ai, Cowork, Codex and ChatGPT Work: NOT_RUN.

## Toolbox 1.12.0, cutaway — 2026-11-07

Baseline: GitHub `main` at `8ab0736`. Source checks PASS: 73 repository tests, Earshot tests on Python 3.12
(74, 2 skipped), marketplace check (28 entries), portable package checks for `toolbox` 1.12.0 and `cutaway` 1.0.0,
`claude plugin validate .` and `claude plugin validate plugins/cutaway`. Isolated Claude config (Claude Code
2.1.319): marketplace add and `claude plugin install cutaway@framecore-works-toolbox` PASS, listed 1.0.0 enabled
(cache 48 KB); a headless `claude -p` session listed `cutaway:cutaway`. The upstream clone, `npm ci`, builds, films,
Kokoro, claude.ai, Cowork, Codex and ChatGPT Work: NOT_RUN.

## Toolbox 1.11.0, stickman-kino — 2026-11-07

Baseline: GitHub `main` at `398ae3d`. Source checks PASS: 73 repository tests, Earshot tests on Python 3.12
(74, 2 skipped), marketplace check (27 entries), portable package checks for `toolbox` 1.11.0 and
`stickman-kino` 1.0.0, `claude plugin validate .` and `claude plugin validate plugins/stickman-kino`.
Isolated Claude config (Claude Code 2.1.319): marketplace add and `claude plugin install
stickman-kino@framecore-works-toolbox` PASS, listed 1.0.0 enabled (cache 48 KB); a headless `claude -p` session
listed `stickman-kino:stickman-kino`. The upstream clone, `npm ci`, Kokoro, renders, claude.ai, Cowork, Codex and
ChatGPT Work: NOT_RUN.

## Toolbox 1.10.0, pinterest-references — 2026-11-06

Baseline: GitHub `main` at `8c39edc`. Source checks PASS: 73 repository tests, Earshot tests on Python 3.12
(74, 2 skipped), marketplace check (26 entries), portable package checks for `toolbox` 1.10.0 and
`pinterest-references` 1.2.0, `claude plugin validate .` and `claude plugin validate plugins/pinterest-references`.
Isolated Claude config (Claude Code 2.1.319): marketplace add and `claude plugin install
pinterest-references@framecore-works-toolbox` PASS, listed enabled. MCP server start and a live search in this
session: NOT_RUN (the permission classifier blocked running the external package); owner cloud search
PASS_REPORTED. claude.ai, Cowork, Codex and ChatGPT Work: NOT_RUN.

## Toolbox 1.9.0, gsap-skills, motion-launch-videos, manim-skill, papercut-explainer — 2026-11-06

Baseline: GitHub `main` at `cc1b3de`. Source checks PASS: 73 repository tests, Earshot tests on Python 3.12
(2 skipped), marketplace check (25 entries), portable package check for `toolbox` 1.9.0, `claude plugin validate .`
and `claude plugin validate plugins/papercut-explainer`. Isolated Claude config (Claude Code 2.1.318): marketplace
add, `claude plugin install` of `gsap-skills`, `motion-launch-videos`, `manim-skill` and `papercut-explainer` PASS,
all listed enabled; a headless `claude -p` session listed the 8 `gsap-skills:gsap-*` skills, the 13
`motion-launch-videos:motion-*` skills, `manim-skill:manim-skill` and `papercut-explainer:papercut-explainer`.
GSAP text A/B: 1 case. Renders, the papercut clone, claude.ai, Cowork, Codex and ChatGPT Work: NOT_RUN.

## Toolbox 1.8.0, gl-transitions, threejs-skills, bang-motion — 2026-11-06

Baseline: GitHub `main` at `1234d6f`. Source checks PASS: 73 repository tests, Earshot tests on Python 3.12
(74, 2 skipped), marketplace check (21 entries), portable package check for `toolbox` 1.8.0 and
`claude plugin validate .`. Isolated Claude config: marketplace add, `claude plugin install` of
`gl-transitions`, `threejs-skills` and `bang-motion` PASS, all listed enabled; a headless `claude -p` session listed
`gl-transitions:gl-transitions`, the 13 `threejs-skills:threejs-*` skills and `bang-motion:bang-motion`. Headless
A/B for threejs-skills: 1 case, 2 runs, about 26 s. Renders, claude.ai, Cowork, Codex and ChatGPT Work: NOT_RUN.

## Toolbox 1.7.0, pixelfx wrapper — 2026-11-05

Baseline: GitHub `main` at `e9fe001`. Source checks PASS: 73 repository tests, Earshot tests on Python 3.12
(2 skipped), marketplace check (18 entries), portable package checks for `toolbox` 1.7.0 and `pixelfx` 0.3.0,
`claude plugin validate .` and `claude plugin validate plugins/pixelfx`. Isolated Claude config: marketplace add,
`claude plugin install pixelfx@framecore-works-toolbox` PASS, listed enabled at 0.3.0. The wrapper's pinned
clone, the upstream render tools, claude.ai, Cowork, Codex and ChatGPT Work: NOT_RUN.

## Toolbox 1.2.4, ChatGPT Work install route — 2026-10-30

Unit tests, marketplace check, package check for `toolbox` 1.2.4, Earshot tests under
Python 3.12 (54, one new for the missing locks), `claude plugin validate .` and an
isolated Claude Code install of `toolbox` 1.2.4: PASS. A lean 29-file copy without
`light.txt`/`full.txt` reports `status` `unavailable` and `install --tier light --yes`
stops before any download, naming the missing lock. The documented check-and-zip cell
built a 31-file and a 29-file ZIP with every git blob hash matching. ChatGPT Work
installation: NOT_RUN.

## Toolbox 1.2.3, claude.ai sync fixes — 2026-10-29

Baseline: GitHub `main` at `47e9378`. Owner's claude.ai sync at that commit: 2 plugins skipped
(`ffmpeg-skill`, `pixel-plugin`: top-level `bin/`), 5 warnings (`toolbox` description over 1,024
characters; `motion-designer` `$schema`; `hallmark` angle brackets). Source checks PASS: 55
repository tests, 52 Earshot tests on Python 3.12, marketplace check (21 entries), portable
package check for `toolbox` 1.2.3, `claude plugin validate .` and `plugins/toolbox`;
`toolbox` 1.2.3 installed in an isolated Claude config; manual Claude Code install of both
new app notes from a clone at the pin PASS in an isolated config. claude.ai re-sync after
the push (Check for updates in the owner's account, Chrome on the owner's Mac, 2026-10-30
00:43 local): "Updated to 39b7bf0", 0 skipped, 3 warnings in 2 upstream plugins
(`motion-designer` `$schema`; `hallmark` angle brackets, two lines); the `toolbox`
description warning is gone.

## Toolbox 1.2.2, app note scenario-kinetic-film removed — 2026-10-29

Baseline: GitHub `main` at `a656a4a`. Source checks PASS: repository tests, Earshot tests on
Python 3.12, marketplace check (23 entries), portable package check for `toolbox` 1.2.2,
`claude plugin validate .`; `toolbox` 1.2.2 installed in an isolated Claude config.

## Toolbox 1.2.1, app note scenario-kinetic-film — 2026-10-29

Baseline: GitHub `main` at `215068b`. Source checks PASS: 52 repository tests, Earshot
tests on Python 3.12, marketplace check (23 entries), portable package check for
`toolbox` 1.2.1, `claude plugin validate .`. Isolated Claude config: `toolbox` 1.2.1
installed and its cache holds the new `apps.json` and index rows. Archive: SHA-256
matches the hash in the upstream download URL; unzip into a temporary HOME skills
folder and removal PASS. NOT_RUN: rendering a film, Scenario MCP generation, host
invocation of the skill, ZIP hash of the portable package.

## Toolbox 1.2.0, recommended tools moved from Creative Studio — 2026-10-29

Baseline: GitHub `main` at `343f74f`. Source checks PASS: 52 repository tests
(including 8 new app-note tests), 52 Earshot tests on Python 3.12, marketplace check
(23 entries, 2 app notes, Earshot built in), portable package checks for `toolbox`
and the new `rea` wrapper, `claude plugin validate .` and `claude plugin validate plugins/rea`.
Toolbox ZIP: 31 files (adds `apps.json`), SHA-256 `7ed68164ef32dae45a875be079363e6411b699ed12ab4ed65ef27a8fa6048a58`.

Isolated Claude config: marketplace add, then `claude plugin install` PASS for
`pixel-plugin`, `taste-skill`, `hairline`, `huashu-art-motion`, `anatomy` and `rea`
(wrapper), and for `toolbox` 1.2.0 (cache holds `apps.json`). A headless `claude -p`
session listed every new skill: 9 `pixel-plugin:` skills and commands,
`taste-skill:taste-skill`, `hairline:hairline-create` and `hairline:hairline-adopt`,
`huashu-art-motion:huashu-art-motion`, `anatomy:anatomy`, `rea:rea`.

Code review (independent subagent, read-only): 3 blockers, 3 important, 2 minor.
Fixed: `upscayl` and `opencreator` rejected for default telemetry; `rea` moved to our
own wrapper because the upstream skill runs `rea-agents@latest` and `setup`;
`check_apps` hardened (duplicates, malformed file) with tests; pixel-plugin Cowork
wording and Windows bash note; CLAUDE.md app-note gate line; README app-note table.
Not changed: no cross-check of `apps.json` upstream/version against the review (minor).

NOT_RUN: starting any MCP server (`aseprite` prebuilt binary, `rea-agents@6.5.0`
from npm), using each skill on a real task, Voicebox app, iso-glow archive re-download
(isoglow.dev blocked by this session's proxy; Studio's 2026-10-18 checksum stands),
claude.ai/Cowork installs, ChatGPT Work and Codex. Saved Work update: pending
(Kamil updates Work from this repository).

## Toolbox 1.1.0, Earshot built in — 2026-10-29

Baseline: GitHub `main` before this release. Source checks PASS: 44 repository
tests (`python3 -m unittest discover -s tests`), 52 Earshot tests on Python 3.12
(`tests/earshot/`: 24 moved, 15 capability including the import guard, 13 envelope), marketplace
check (17 entries), portable package check, `claude plugin validate .`.
The Toolbox ZIP has 30 files, one skill, the capability, the contract schema
(SHA-256 `e7cc0f4e612395768e8c8c6cf2a033a555bc69b4c8ea5ca45c4db019a342897a`) and
the Leon Lin attribution; ZIP SHA-256
`1ffcd5f312465a6ff1db62399c78c992525635ff77b9e860b1cd8e4369978695`. Code review (0 blockers; 3 important and 7 of 9 minor fixed; kept: origin wording, stale lock-file
header comments kept byte-identical), plugin validator PASS and skill review fixes applied.

Isolated Claude config: marketplace add and `toolbox` install PASS at 1.1.0, the
cached package contains `capabilities/earshot/scripts/runtime.py`; installing
`earshot-audio` fails as expected (not in the marketplace). Unmocked envelope run
of `status` on an empty root: `succeeded`, readiness `unavailable`, nothing
written to the root; `install --tier light` without `--yes`: `needs_consent`.

NOT_RUN: engine installation, model reuse on a real root (owner's Mac root),
full-tier inference, fresh client invocations in Claude apps, ChatGPT Work and
Codex. Saved Work update: pending (prompt in the shared handover folder).

## Catalog cleanup 1.0.3 — 2026-10-28

Owner-approved removal: 33 entries before, 18 after (17 tools plus the index).
The [historical removal handover](handover-claude-code-2026-10-28.md) records the
exact IDs, configuration scope, preservation evidence and client-state limits.

Source checks PASS: 37 repository tests, 24 Earshot tests (existing Python 3.12),
marketplace consistency, both portable package checks/builds, Claude marketplace
validation and git diff whitespace. All 17 retained marketplace tool objects,
Earshot source, scripts/tests, UX records and four old removed reviews are unchanged.
All 30 dedicated files are absent. An 82-term scan includes hidden/ignored files,
aliases, unique source addresses and configuration keys; only clearly historical
removal records may name removed tools. The six-file catalog ZIP matches source
exactly and contains no removed-tool reference. SHA-256:
`03518f89a31fdb956f4cdd024fd12904a1a0e4aa76c8a57c5df295b536d1ff91`.

Isolated Claude marketplace add, catalog installation and list PASS at 1.0.3;
a removed-entry installation fails as expected after source verification.
Isolated Codex catalog-file plan/install/verify PASS (FILES_VERIFIED; baseline
commit used as fixture marker, candidate content checked separately).
Temporary scope only: no normal user installation was changed. Fresh client
invocations remain NOT_RUN. The existing Claude validation advisory is recorded
in the handover; it does not fail validation.

Saved Work synchronization is pending: no verified editable Toolbox identity was
found, and no duplicate was created. The handover contains the exact update
prompt and requires explicit file deletion plus complete inventory readback.
All earlier sections below are historical evidence for earlier releases.

## ffmpeg-skill catalog entry — 2026-10-28

Catalog 1.0.2 adds the upstream `kajisho5/ffmpeg-skill` version 2.17.3 pinned to
`1ae1bdf1ca0adbb1606fbca493948b1bbb2f83ff`. No upstream implementation is
bundled in the catalog. A separate temporary skill-directory install reproduced
the skill and 145 source files in its five payload folders byte-for-byte; its
installed static contract reports 42 tools. Earlier synthetic tests passed for
contract, MCP exposure, changed-source refusal, audio offset/drift, multicam
and HDR-to-SDR. Catalog source checks: 37 repository tests and 24 Earshot tests
PASS; marketplace check reports 33 entries; both local packages validate.
The six-file 1.0.2 catalog ZIP matches its source and contains the new row.
An isolated native Codex catalog helper install and verify returned
`FILES_VERIFIED` (synthetic source-commit marker; host activation NOT_RUN).
The upstream plugin's marketplace install, Claude validation,
fresh Work/Codex/Claude client discovery, speech engines and real footage
remain NOT_RUN. Its root `bin/` is present; claude.ai / Cowork compatibility
is not established. See the [review](../reviews/ffmpeg-skill.md) for scope.

## Earshot addition — 2026-10-28

Catalog 1.0.1 and Earshot Audio wrapper 1.2.0, based on GitHub
`e77cb913fad54d840bec02e42fd9a6d805b335e8`. Source checks: 37 repository tests
and 24 Earshot wrapper tests PASS; marketplace has 32 entries. Both portable
packages validate and build independently. The native Codex test installs Earshot
without the Toolbox catalog or any sibling plugin. All 282 files in the selected
upstream checkout match the recorded source hashes. Only package metadata was
resolved for dependency locks; no upstream engine or model installation ran.

Fresh host activation, engine rendering and full-tier inference remain NOT_RUN.
The existing saved Work Earshot 1.1.0 release was inspected and remains unchanged.
See [Earshot review](../reviews/earshot-audio.md) for scope and limitations.

## Original portable catalog release

Date: 2026-10-28. Version: 1.0.0.
GitHub baseline: `e0e023432f7258792ecad07745306ea330e9c400`.
Imported repository tree: `ecaf375b0f5cb5ac7af5f59aca9d4d500c83b455`;
all 77 original files matched their Git blob identities before edits.

| Check | Result | Scope |
| --- | --- | --- |
| Existing marketplace tests | PASS, 29 tests | Existing pins, categories and catalog consistency |
| Distribution tests | PASS, 7 tests | Complete reproducible ZIP, manifest drift, prohibited files, isolated install/verify, repeat and conflict preservation |
| Marketplace check | PASS, 31 entries | No catalog entries added or removed |
| Portable package check | PASS | Three matching manifests and discoverable skills |
| Archive readback | PASS | Exactly one complete plugin; SHA-256 equality with source |
| Codex native file installation | PASS in temporary directories | No user installation or host activation implied |
| Current Claude CLI validation and install | NOT_RUN | Claude CLI unavailable in this environment |
| Fresh Claude, ChatGPT Work and Codex invocation | NOT_RUN | Requires actual host installation/activation |
| Third-party tools on Work / Codex | Unknown | This change does not adapt or execute catalog entries |
| Remote GitHub Actions | NOT_RUN at source preparation | Inspect the workflow for the published commit |

The prior Claude owner/CLI results in `docs/toolbox.md` remain historical evidence
for the older package. They are not tests of the new portable release.
Maintainer plugins listed in `CLAUDE.md` (Superpowers, plugin-dev and review
agents) are not available in this session; direct source review and the checks
above were used. No upstream installers, hooks or tests were executed.

Open Assets already has all three manifests at version 0.2.1. Its GitHub main
was `dcb26ae1f779e034a13442bbb4c50075abc8f6d7`; the saved Work source was read
back and checked during this task. Its package was not changed by this release.

Saving or updating an owned Work plugin is a separate deployment step. This
repository change prepares installation packages and guides; it does not create
an account plugin, install catalog tools or modify Creative Studio.
