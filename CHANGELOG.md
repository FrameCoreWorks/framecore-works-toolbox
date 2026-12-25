# Changes

## Toolbox 1.25.4 — 2026-12-25

Trigger: hostile post-release review of 1.25.3.

- The audio gate rejects digital silence, reports unmeasurable levels as null and refuses a non-finite tolerance.
- The Codex installer reads a skill name written on the line after its key, so it no longer installs a second copy.

## RIFE wrapper 1.1.2

- Give the fractional frame rate support shipped with Toolbox 1.25.3 its own wrapper version. The binary and model pins are unchanged.

## Toolbox 1.25.3 — 2026-12-25

Trigger: the owner's full review of the plugins (Codex GPT-6.3 Astra analysis, reviewed patch by patch).

- Earshot checks large files a little at a time, calculates spectra in faster batches when NumPy is there, measures effects in one pass without trailing silence, and no longer lets invalid loudness or peak readings pass.
- Cue checks tell an unheard section from a moment past the end of the recording.
- Frame-rate smoothing accepts exact fractional rates and stops early when the target is too low.
- Setup finds renamed copies of Toolbox; the menu says what printing and live checks need.

## Toolbox 1.25.2 — 2026-12-23

Trigger: owner request 2026-12-23 (better sound effects and music in all plugins). Effects made in code for one film had no honest check: a switch rang like a cowbell and nothing said so.

- Earshot's reference says how to test such an effect: what it resembles without a hint first, then against that answer; the sound changes, never the question; typical causes; what still needs a recording.
- Evidence: the steps come from about 30 effects made in FrameMotion and read by the local models in a Claude cloud sandbox. Listening by a person: `NOT_RUN`.
- No entry added, updated or removed; no change to the engine.

## Toolbox 1.25.1 — 2026-12-23

Trigger: a fresh-eyes check of all five plugins (owner request 2026-12-23).

- The plugin description says in plain words what Toolbox is and ends like the other companions': "Works standalone or as Creative Studio's tools companion."
- Fix: the README said Toolbox is already installed next to Creative Studio "in Claude". That is true in Claude Code; in the Claude apps each plugin is turned on by hand.
- Fix: the pull request template linked to a file that is not there.
- No entry added, updated or removed; no change to the skill or the engine.

## Toolbox 1.25.0 — 2026-12-23

Trigger: owner decision 2026-12-23: the plugins should also work as a production team with several agents, only on the user's explicit wish.

- Earshot knows how to work as one role of a team (mixing engineer) when another agent's brief asks for it. One agent stays the default, and Toolbox never starts helpers. The team itself is run by Creative Studio.
- No entry added, updated or removed; no change to the engine. Checks: `docs/verification.md`.

## Toolbox 1.24.0 — 2026-12-23

Trigger: owner decision 2026-12-23 ("Tak, zrób paszport projektu"): the plugins should share one project file, so that the user explains the project once.

- Earshot reads the sound direction from `framecore-passport.json` (contract `framecore-passport/1`, owned by Creative Studio) when the project has one, and adds each kept sound with its source and licence. Without the file nothing changes.
- No entry added, updated or removed; no change to the engine. Checks: `docs/verification.md`.

## Toolbox 1.23.0 — 2026-12-23

Trigger: owner request 2026-12-23 to make the descriptions and READMEs of all plugins clear and consistent with Creative Studio.

- The index skill is a fifth shorter (24.8 to 19.8 KB): "Use" and "Watch out" notes moved to `references/entries.md` and are read only for the entry the user asks about. A new check keeps the notes and the list in step.
- README rewritten for ordinary users: what Toolbox is, the catalogue, what reaches further than instructions, install by pasting the link. The same shape as the other FrameCore Works repositories.
- Fix: `docs/toolbox.md` said "16 marketplace tools" and "no scripts"; both were out of date. `docs/architecture.md` still described Earshot as a separate plugin.
- Public text says "ChatGPT" instead of "ChatGPT Work" (owner 2026-12-22).
- No entry added, updated or removed; no change to Earshot. Checks: `docs/verification.md`.

## Toolbox 1.22.1 — 2026-12-22

Trigger: Dependabot alerts (owner request 2026-12-22, "zrób to, co dependa pod zalecenia").

- Earshot's optional full engine: `filelock` 4.2.4 to 4.7.0 (hash-locked), which closes the filelock alerts.
- Not changed: `torch` and `transformers` in the full engine (major upgrades that need the 1.1 GB engine tested
  against upstream Earshot 0.4.0), and `pillow` (no fixed release for the remaining alert).

## Toolbox 1.22.0 — 2026-12-22

Trigger: owner decision 2026-12-22 (decision card, "Dodaj z wyjątkiem"), after a 1.21.0 trial in which the catalog had no tool for a client offer as PDF.

- New entry `pdf-design` (Georgi45/pdf-design, MIT, 1.2.0 at a4d5444): offers, reports, one-pagers and 16:9 decks as designed PDFs, printed through a local browser. No hooks, MCP servers, accounts, keys or package installs.
- Bounded exception to the reject gate, recorded in `CLAUDE.md` and the review: its font download and brand-site reader send a Chrome-like user agent. In our trial Claude ran the font download on its own, so the index says how to avoid it.
- 14 marketplace entries. Checks: `docs/verification.md`.

## Toolbox 1.21.0 — 2026-12-22

Trigger: owner request 2026-12-22 (evaluation of all five plugins; "teraz to co w kolejce Toolbox i Open Assets jedź"), package 12 of the approved plan.

- Every third-party plugin entry was compared with its upstream's current commit, as data. All licences are still MIT.
- `hallmark` 7ec8682 to 04977e1 (still 2.0.0): fixes to screenshot checks, the slop linter and image batches, two new themes. `sepia` fb06be7 to c2d7c3d (0.12.4 to 0.14.0): a rewrite no longer adds doubts or verdicts, quotes are protected. No new hooks, hosts or installs in either.
- Held at the current pin until the owner decides: `taste-skill` 2.6.0 (skill folder grows from about 39 to 122 MB and its Stop hook script was largely rewritten), `marketing-skills` 2.14.65 (a new optional script sends requests under crawler user agents such as Googlebot), `antislop` 4.1.4 (a new skill installs unpinned packages, which the reject gate forbids).
- No update needed: `logo-design` and `wondelai-ux-design` (nothing changed in what we list), `nateherk-design`, `web-quality-skills` (pin is current).
- Index skill: the menu rule said two blocks and described three; `web-quality-skills` had a command with no skill name.
- Checks: `docs/verification.md`.

## Toolbox 1.20.0 — 2026-12-22

Trigger: owner request 2026-12-22 (evaluation of all five plugins: "także tego earshota, żeby lepiej analizował wszystko"), package 4 of the approved plan.

- New Earshot script `capabilities/earshot/scripts/sound_map.py` (our own code, ffmpeg and standard library only; no runtime, models or network). `map` writes `framecore-sound-map/1`: speech, music, noise and silence with confidence, loudness, noise under the voice, hits, faults (clipping, hum, noise, rumble, echo, dropouts, one-sided, out of phase) with evidence and a repair, and the music's tempo, bars and sections. `compare` sets a file against a reference track, `cues` measures sound against picture, `effect` places one sound effect.
- `music_map.py` is a byte-identical copy of FrameCut's file; change it in FrameCut first.
- `references/earshot/earshot.md`, the index skill, `capabilities.json` (`separate_tools.sound_map`), review and docs describe it. New `tests/earshot/sound_map_test.py` (generated audio).
- Not changed: Earshot's pinned engine, its locks and its consent rules.
- Measurements, limits and what was not run: docs/verification.md. macOS, human listening and a client film NOT_RUN; claude.ai install NOT_RUN; Codex and ChatGPT Work NOT_RUN.

## Toolbox 1.19.1 — 2026-12-07

Trigger: owner request 2026-12-07 ("zrób tak, żeby Toolbox był częścią marketplace'u i doinstalowywał się razem z główną"). Checked first: Studio's marketplace `framecore-works` already lists `toolbox` (git-subdir of this repository, following `main`) and names it as Studio's dependency; a fresh Studio install in an isolated Claude Code 2.1.337 configuration brought `toolbox@framecore-works` 1.19.0 with FrameMotion and FrameCut. The gap was in the text: the README's Claude routes, `INSTALL.md` and the index's `references/installation.md` (what the model reads when asked to install Toolbox) gave only this repository's marketplace for `toolbox`, inviting a second copy next to Studio's.

- Those three places now say that with Creative Studio, Toolbox comes from Studio's marketplace (`toolbox@framecore-works`) and this marketplace is added only for catalog entries; Toolbox alone still installs `toolbox@framecore-works-toolbox` from here. No manifest entry changed.
- Checks: see the PR. claude.ai install NOT_RUN; Codex and ChatGPT Work NOT_RUN.

## Toolbox 1.19.0 — 2026-12-03

Trigger: bounded task the owner opened on 2026-12-03 (OK for "odsiew SFX Toolbox" and "pomiar głośności"): the proposals from the 2026-11-30 motion research handover (screen bad sound effects, set their level against the music, check loudnorm's `normalization_type` because ffmpeg can silently compress) and the 2026-12-02 review of 102 finished reels (12 masters over 0 dBTP, several far too quiet; new rule: every master is measured before delivery).

- New Earshot script `capabilities/earshot/scripts/audio_gate.py` (our own code, ffmpeg only, no runtime, models, packages or network): `screen` rejects boomy (over 65% of power under 150 Hz), hissy (over 35% over 8 kHz), too long (whoosh or riser over 1.2 s, other one-shots over 2.5 s) and clipping effects and, with `--bed`, gives each a starting `gain_db` against the music; `master` gates -14 LUFS +- 1 and true peak <= -1 dBTP and reports whether a linear two-pass loudnorm is possible (`normalization_type`); `loudnorm-check` reads a render log and fails unless the mode was `linear`.
- `references/earshot/earshot.md`, the index skill's Earshot routing, `capabilities.json` (`separate_tools.audio_gate`), the Earshot review (with Improvement evidence rows) and docs describe it. New `tests/earshot/audio_gate_test.py` (8 tests, generated audio).
- Not changed: no sound packs added to the repository; Earshot's pinned engine and its consent rules are untouched.
- Checks: see the handover `docs/handover-claude-code-2026-12-03.md`. Real reels NOT_RUN; claude.ai install NOT_RUN; Codex and ChatGPT Work NOT_RUN.

## Toolbox 1.18.3 — 2026-11-29

Trigger: two independent audits of the five FrameCore Works repositories (2026-11-29), each finding checked at the source first.

- `scripts/check_marketplace.py` compares the README's commit and version cells with the manifest (test first); it found the one stale row, `taste-skill` `12af471` (2.1.5), now `f6b7657` (2.5.1).
- CI: job timeout, checkout without persisted credentials, the portable check and `claude plugin validate --strict` (Claude Code 2.1.296, as in the other repositories) for the root marketplace and every local plugin; `test_distribution.py` covers `pinterest-references` too.
- Every local plugin manifest declares `"license": "Apache-2.0"` (our wrappers and index; upstream licences stay in each `UPSTREAM.md` and review). Toolbox's starter prompt is in English, like the rest of the repository.
- `pinterest-references`: the index and README say it is an explicit opt-in and that Pinterest's terms restrict automated collection.
- One route per Studio user: `docs/install.md` and the index skill say that with Creative Studio, Toolbox comes from Studio's marketplace (`toolbox@framecore-works`) and the Toolbox marketplace is added only for catalog entries.
- Not changed after checking: the Codex manifests of `rea` and `pinterest-references` point to `./.mcp.json` on purpose (Codex's format; the portable `mcp.json` is validated against it); `apps.json` is empty but the index's "Needs your computer" block applies only when a row exists. Release tags start at v1.15.1; earlier versions stay untagged as history.
- Checks: `python3 -m unittest discover -s tests`, `python3.12 -m unittest discover -s tests/earshot -p '*_test.py'`, `python3 scripts/check_marketplace.py`, the portable check for 4 plugins and `claude plugin validate --strict` (Claude Code 2.1.332) in the Claude cloud sandbox. claude.ai install `NOT_RUN`; Codex and ChatGPT Work `NOT_RUN`.

## Toolbox 1.18.2 — 2026-11-27

Trigger: defect seen in real use, the first run on the owner's Mac (2026-11-27): the Mac's ffmpeg rejected `-vsync 0` in the frame extract, so `run` stopped before RIFE started.

- `rife-interpolate` 1.1.1: the extract uses `-fps_mode passthrough` (ffmpeg 5.1 and later) instead of `-vsync 0`; new test. Index version 1.18.2.
- Mac GPU run recorded: see docs/verification.md.

## Toolbox 1.18.1 — 2026-11-27

Trigger: the owner's handover of 2026-11-27 from a cloud project ("interpolacja 60 fps przez RIFE w chmurze": nihui 20221029, rife-v4.6, Mesa llvmpipe, 24 to 60 fps), checked on the pinned TNTwise fork.

- `rife-interpolate` 1.1.0: on Linux the launcher reports `vulkan` in `status` and refuses `run` until a Vulkan driver exists (Mesa's `mesa-vulkan-drivers` and `libvulkan1`, installed after the user's yes); it never uses the program's own `-g -1` CPU switch, which wrote garbage in-between frames in our test. Every ffmpeg call uses `-nostdin`; Linux runs use `-j 1:4:2`; a rate that is not a power-of-two multiple (24 to 60) needs a rife-v4 model; new `--max-height` for previews; the encode writes exactly the planned frame count; `--cpu` removed.
- The skill adds the cloud path with timings, one shot per run, captions and watermarks after interpolation, the original sound, and `minterpolate` as the weaker fallback. Index row, docs and review updated; index version 1.18.1.
- Checks: see docs/verification.md.

## Toolbox 1.18.0 — 2026-11-27

Trigger: owner request 2026-11-27 (link to nihui/rife-ncnn-vulkan: "kandydat do Toolboxa ... jako interpolator do upłynnienia nagrań"), then the owner's choice of the TNTwise fork on the decision card.

- New Creative entry `rife-interpolate`: TNTwise/rife-ncnn-vulkan (MIT) at `5eea93c` (release 20250112) through our own wrapper `plugins/rife-interpolate` 1.0.0. Smoother footage, slow motion and filled-in low-frame-rate renders with RIFE (default model rife-v4.26) on the graphics card. The launcher `scripts/rife.py` downloads the pinned macOS or Linux asset only after the user's yes, checks SHA-256, keeps the program and chosen models in `~/.cache/framecore/rife/20250112` and runs through ffmpeg; `sheet` makes a source/new/source strip for the frame check.
- Review, docs, README row and note, index row and details added; new `tests/test_rife_launcher.py`; README entry count 13; index version 1.18.0.
- Checks: see docs/verification.md.

## Toolbox 1.17.0 — 2026-11-17

Trigger: owner request 2026-11-17 ("przeniósł wszystkie skille lub paczki lub repo, które odpowiadają za motion graphics 1 do 1"), after Toolbox 1.16.0: every motion graphics source moves to FrameMotion, which bundles it in full (FrameMotion 0.4.0) with its own layer on top.

- Removed 6 catalog entries: `hairline`, `threejs-skills`, `bang-motion`, `gsap-skills`, `manim-skill`, `papercut-explainer` (manifest, README rows, index rows and details, their docs, and the wrapper `plugins/papercut-explainer`). Their reviews stay with `Status: removed` and a History line.
- Removed the three built-in reel style packs (`varg-motion-styles`, `claude-video-styles`, `iart-explainer-styles`): their folders, `capabilities.json` entries, index rows and details, the reel-styles section and `references/reel-styles.md`. The 2026-11-12 pack exception in `CLAUDE.md` is closed; motion tools go to FrameMotion.
- The welcome drops "Ready reel styles" and video and animation from the plugin groups (changed welcome text; it still opens the catalog).
- Kept: Earshot and the non-motion entries (`logo-design`, `hallmark`, `nateherk-design`, `sepia`, `wondelai-ux-design`, `taste-skill`, `pinterest-references`, `antislop`, `web-quality-skills`, `rea`, `marketing-skills`).
- README entry count 12; index version 1.17.0.
- Checks: see docs/verification.md.

## Toolbox 1.16.0 — 2026-11-17

Trigger: owner decision 2026-11-17 ("Usuń 12 silników z toolbox"), after the FrameMotion, Studio and FrameCut cooperation test of the same day: FrameMotion 0.3.0 bundles these tools as its own engines, so Toolbox listed them twice.

- Removed 11 catalog entries: `animate`, `anatomy`, `motion-designer`, `gl-transitions`, `brag`, `stickman-kino`, `cutaway`, `motion-launch-videos`, `huashu-art-motion`, `pixelfx`, `rea-video` (manifest, README rows, index rows and details, their docs, and the wrappers `plugins/stickman-kino`, `plugins/cutaway`, `plugins/pixelfx`, `plugins/rea-video`). Their reviews stay with `Status: removed` and a History line.
- Removed the built-in reel style pack `animation-skills-styles` (FrameMotion's Reels engine carries the same five engines): its folder, `capabilities.json` entry, index row and reel-styles section. Three packs remain.
- Kept: Earshot (Creative Studio and FrameCut use it when FrameMotion is not installed; both share one engine), `hairline`, `gsap-skills`, `threejs-skills`, `manim-skill`, `papercut-explainer`, `bang-motion` and every non-motion entry.
- README entry count 18; index version 1.16.0.
- Checks: see docs/verification.md.

## Toolbox 1.15.1 — 2026-11-14

Trigger: owner request 2026-11-14 ("Toolbox powitanie też popraw", no link to Creative Studio) and approval ("Tak") of the welcome text.

- The catalog reply opens with a fixed welcome, `skills/toolbox/assets/startup-welcome.en.md`, embedded byte-identically in the skill's "Reply format" step 1: what Toolbox is, Earshot, plugin groups and reel styles, the no-account rule and the lead-in to the numbered list. It replaces the line "tools I recommend next to Creative Studio". English in the repository; translated in full into the user's language.
- New `tests/test_welcome.py` checks the embedded copy against the asset.
- Checks: see docs/verification.md.

## Toolbox 1.15.0 — 2026-11-13

Trigger: owner request 2026-11-13 ("Dodaj też to jako dodatek do toolboxa. No i też do motion video."), with the link to JuneYaooo/rea-video.

- New Creative entry `rea-video`: JuneYaooo/rea-video (Apache-2.0) at `ab8580e` (0.1.0) through our own wrapper `plugins/rea-video` 1.0.0. Shot-by-shot reverse engineering of a reference video (how each picture was made, editing package, voice, music and sound effects, footage to collect, remake plan). The wrapper clones the pinned upstream into the project after the user's yes without its third-party sample videos, installs 27 exact dependency versions in `rea-video/.venv` (Python 3.13 or 3.14, wheels only, no build isolation) and keeps the tool's preferences and hash-checked models in the project; never the upstream `install_skill.sh`, an unpinned git install or the `[asr]` extra. External vision model only with the user's own key and yes; capsule-cinema and ChatCut remakes are not the default.
- Review, docs, README row and note, index row and details added; README entry count 29; index version 1.15.0.
- Checks: see docs/verification.md.

## Toolbox 1.14.0 — 2026-11-12

Trigger: owner request 2026-11-12 ("To weź się wgraj jako do toolboxa. To będą takie już dodatkowe asety."), after the research "FrameMotion – research gotowych stylów rolek" (first four candidates).

- Four built-in reel style packs in `plugins/toolbox/capabilities/reel-styles/`, byte-identical MIT copies with `UPSTREAM.md` and `SHA256SUMS`, listed in `capabilities.json`, the index and README:
  - `varg-motion-styles`: vargHQ/skills `ff940b6`, five local skills (kinetic-type-art, motion-formats, title-design, transition-craft, caption-styles); the 73 other skills and the two hosted varg.ai MCP servers are left out.
  - `claude-video-styles`: ItsssssJack/claude-video-2 `18891e4`, 21 looks (`STYLE.md` and reference pieces), references and the motion starter; gallery videos and the Higgsfield client left out.
  - `animation-skills-styles`: artemnovitckii/claude-animation-skills `5dbea55`, five 9:16 reel engines with `kit/`; `stick-figure` and `install.sh` left out; setup only after the user's yes.
  - `iart-explainer-styles`: iart-ai/explainer-video-skills `3c13a1b`, five explainer method skills.
- New reference `skills/toolbox/references/reel-styles.md` (how to pick and use a style, full style list) and a "Built-in reel styles" section in the Toolbox skill.
- CLAUDE.md: bounded owner exception "Reel style packs" to the no-upstream-copy rule.
- Checks: see docs/verification.md. Test reel (swiss-grid, 9:16, 8 s) rendered with HyperFrames 0.8.34 and frame-checked every 0.5 s: PASS. Engine renders of animation-skills-styles NOT_RUN (the session blocked running downloaded upstream code). claude.ai, Cowork, Codex and ChatGPT Work activation NOT_RUN.

## Toolbox 1.13.0 — 2026-11-11

Trigger: owner decisions 2026-11-11 on the research intake (Studio implementation handover, Phase C): "TasteSkill: update to 2.5.1, Stop hook approved, still run the Toolbox review and isolated install test"; Cinecode and Vork recorded as rejected.

- `taste-skill` updated from 2.1.5 (`12af471`) to 2.5.1 (`f6b7657`): professional company websites with a real-browser checker and a finish gate that runs as a Stop hook while the skill is loaded (local Chrome, writes `.taste-skill/` in the project, timeout 600 s). Review, docs, README note and index note updated.
- New rejected reviews: `lemo-opuscar` (its setup clones and updates the unpinned main branch into `~/lemo-opuscar`), `cinecode` (unpinned git-clone install into `~/.claude/skills`, hooks on every prompt and tool call) and `vork` (no skill or plugin manifest, non-open licence, separate GPU runtime). Not listed.
- Checks: see docs/verification.md. Isolated Claude install of `taste-skill` 2.5.1 PASS; the Stop hook, a headless session, claude.ai, Cowork, Codex and ChatGPT Work: NOT_RUN.

## Toolbox 1.12.0 — 2026-11-07

Trigger: owner request 2026-11-07 ("Dodaj ten kataway do toolboxa, ale z zaznaczeniem, że to najlepiej działa z
opusem 5,5"), after the review of Nyxera0x/cutaway; an explicit exception to the stabilisation stage.

- New Creative entry `cutaway`: Nyxera0x/cutaway (MIT, built on whaleyxbt/claude-motion) at `5d8f1c6` (1.0.0)
  through our own wrapper `plugins/cutaway` 1.0.0. The wrapper clones the pinned upstream into the project after the
  user's yes and runs `npm ci` from its lockfile, never `npx skills add`; Playwright's Chromium only after a yes when
  no browser is installed. Owner notes: works best with Claude Opus 5.5; reference images and extra graphics go
  through the user's own image connector (for example GPT Image 2.5); an optional local Kokoro narrator
  (`kokoro-onnx==0.6.1`, `soundfile==0.14.0`, model files checked by SHA-256), asked separately.
- Review, docs, README row and index row added; README entry count 28; index version 1.12.0.
- Checks: unit, marketplace, package (toolbox and wrapper), Earshot tests and `claude plugin validate` pass; isolated
  Claude install PASS with the skill listed; clone, `npm ci`, builds, films and Kokoro NOT_RUN.

## Toolbox 1.11.0 — 2026-11-07

Trigger: owner request 2026-11-07 ("Podaj mi ten adres tego repo i wprowadzaj to repo do toolboxa"), after the
research on stickman repositories for Remotion and HyperFrames; an explicit exception to the stabilisation stage.

- New Creative entry `stickman-kino`: dsauce/stickman-kino (MIT, Prerit Ahuja) at `d3d6653` (npm 1.0.0) through our
  own wrapper `plugins/stickman-kino` 1.0.0. The wrapper clones the pinned upstream into the project after the
  user's yes, runs `npm ci` from its lockfile (HyperFrames 0.8.43, GSAP 3.15.0) and never runs `stickman setup`,
  which installs the voice engine unpinned; the optional Kokoro voice is pinned (`kokoro-onnx==0.6.1`,
  `soundfile==0.14.0`) and asked separately.
- Review, docs, README row and index row added; README entry count 27; index version 1.11.0.
- Checks: unit, marketplace, package (toolbox and wrapper), Earshot tests and `claude plugin validate` pass; isolated
  Claude install PASS with the skill listed; clone, `npm ci`, Kokoro and renders NOT_RUN.

## Toolbox 1.10.0 — 2026-11-06

Trigger: owner request 2026-11-06 ("dodaj konektor Pinterest terryso/mcp-pinterest do FrameCore Works Toolbox"),
an explicit exception to the stabilisation stage, delivered as a pull request at the owner's request.

- New Creative entry `pinterest-references`: terryso/mcp-pinterest (MIT) at `7a6667d` (npm `pinterest-mcp-server@1.2.0`)
  through our own wrapper `plugins/pinterest-references` 1.2.0, with all three tools (search, image info, search and
  download into `~/Pictures/pinterest-references`). Our skill keeps it to references: kept pins get a
  `.reference.json` with pin link and author and never go into finished work. Owner exception to the user-agent
  rule recorded in the review. Needs Google Chrome and Node.js (npx).
- Review, docs, README row and index row added; README entry count corrected to 26; index version 1.10.0.

## Toolbox 1.9.0 — 2026-11-06

Trigger: owner request 2026-11-06 after the A-to-Z review of the Gemini Deep Research report on motion graphics
repositories ("Dodaj oaoercut, manim, kimeur i gsap"), an explicit exception to the stabilisation stage.

- New Creative entry `gsap-skills`: GreenSock's official plugin (MIT) at `aed9cfd`, eight GSAP skills. Text A/B on
  one case: with the skills, the requested SplitText `mask: "chars"` and MorphSVG `shapeIndex: "log"`.
- New Creative entry `motion-launch-videos`: the full upstream plugin Kimeur/motion-launch-videos 2.3.0 (MIT) at
  `5092579`, git-subdir `plugins/motion-launch-videos` (8.6 MB; the 100 MB examples stay out). `motion-story`'s
  unpinned `npx hyperframes` step is named in the docs.
- New Creative entry `manim-skill`: the full upstream plugin Yusuke710/manim-skill 1.0.0 (MIT) at `a0048d9`.
- New Creative entry `papercut-explainer`: 0xS4N4TG/papercut-explainer (MIT) at `ff8223a` through our own wrapper
  `plugins/papercut-explainer` 0.1.0, which clones the pinned upstream into the project after the user's yes and
  never runs the upstream's unpinned clone or `npx skills@latest` step.
- Reviews, docs, README rows and index rows added; index version 1.9.0.
- Checks: unit, marketplace, package and Earshot tests pass, `claude plugin validate` passes for the marketplace and
  the wrapper; isolated Claude installs of all four PASS with their skills listed; renders, claude.ai, Cowork,
  Codex and Work NOT_RUN.

## Toolbox 1.8.0 — 2026-11-06

Trigger: owner request 2026-11-06 after the A-to-Z review of five Deep Research reports ("No to GL Transition
dodajemy. Ten Cloud AIX też. No i myślę, że Bank Motion też będzie dodany ... może być używany jako
uzupełnienie"), an explicit exception to the stabilisation stage.

- New Creative entry `gl-transitions`: the official skill of gl-transitions/gl-transitions (MIT) at `c040bdd`,
  inline manifest declaring `skills/gl-transitions`. Owner test PASS_REPORTED.
- New Creative entry `threejs-skills`: CloudAI-X/threejs-skills (MIT) at `0e18186`, 13 three.js r186 skills,
  inline manifest. Headless A/B on one prompt: without the skills `THREE.Clock`, with them the r186 `Timer`.
- New Creative entry `bang-motion`: the full upstream plugin bangtutorial/bang-motion 1.19.0 (MIT) at `c1aa65e`,
  added as a complement to Studio's motion routes by owner decision (overlap known; skill text in Indonesian).
- Reviews, docs, README rows and index rows added; index version 1.8.0.
- Checks: unit, marketplace, package and Earshot tests pass, `claude plugin validate .` passes; isolated Claude
  installs of all three PASS with their skills listed; renders, claude.ai, Cowork, Codex and Work NOT_RUN.

## Toolbox 1.7.0 — 2026-11-05

Trigger: owner request 2026-11-05 (patch-gg/pixelfx "do toolboxa jako polecane repo"), an explicit exception to
the stabilisation stage.

- New Creative entry `pixelfx`: Patch's MIT library of 244 pixel art effects as code, with sprite sheet export
  and the draft, render, look, refine method. Listed through our own wrapper `plugins/pixelfx` at upstream
  `a841596` (0.3.0): its skill asks once, clones the upstream into the project at that commit and then follows the
  upstream skill, because the upstream skill first clones the unpinned default branch next to the project.
  Review, docs, README row and index row added; index version 1.7.0.
- Checks: unit, marketplace, package (toolbox, pixelfx) and Earshot tests pass, `claude plugin validate` passes
  for the marketplace and the wrapper; isolated Claude install of `pixelfx` PASS; clone and renders NOT_RUN.

## Toolbox 1.6.3 — 2026-11-04

Trigger: GPT Astra external audit 2026-11-04, ORCH-07: an interrupted envelope run (Ctrl-C, a host stopping the
command) left no `framecore-task-result/1`.

- `envelope.py` now catches the interrupt, lets the launcher process stop with it, and writes a `cancelled` result:
  the commands that started, declared outputs that exist (hashed as found, not as complete), and an `interrupted`
  error with the next step. No retry. The exit code is 130.
- Checks: unit, marketplace, package and Earshot tests pass; host reruns NOT_RUN.

## Toolbox 1.6.2 — 2026-11-04

Trigger: GPT Astra external audit 2026-11-04 (Toolbox 1.6.1 at `8652ba3`); every finding below was reproduced in the source first.

- **Earshot task binding (ORCH-01).** With `--request`, `envelope.py` refuses before anything runs when the launcher arguments are not the requested task: another operation (a plan may answer its own operation), another `run` command, a runtime root other than `constraints.runtime_root`, or `--input` files that differ from the request or whose bytes changed since it (SHA-256). Before: a `status` request ran `install --yes` on another root with another file and returned `succeeded`. Standalone use without a request is unchanged.
- **REA wrapper (DIST-001, DIST-002).** The skill description is a quoted YAML scalar; the wrapper ships the portable `mcp.json` (Agent Plugins 1.0, stdio, `rea-agents@6.5.0`) beside `.mcp.json`. `package_plugins.py` now rejects frontmatter a strict YAML parser would reject and a legacy `.mcp.json` without a matching `mcp.json`; the unit tests validate every local plugin.
- **One ChatGPT Work route for entries.** `CHATGPT_INSTALL.md` no longer calls every third-party entry Claude-only: after Toolbox is saved, only entries the user picks are saved, each as its own private plugin by the [entry route](plugins/toolbox/skills/toolbox/references/installation.md#chatgpt-work-an-entry-as-a-private-plugin). That route now carries binary files (fonts, images) by their bytes, compares the written set with the upstream tree, and names any file it could not carry instead of saving an incomplete entry as whole (the saved Huashu Art Motion lacked six fonts its renderer loads at start, and Animate lacked the Riso `sample.png`; audit UPSTREAM-01/02). Repairing those two saved Work plugins is a host step: NOT_RUN here.
- Checks: unit, marketplace, package and Earshot tests pass; host reruns NOT_RUN.

## Records — 2026-11-01: README quick start

Trigger: Grok external review 2026-11-01 (quick win: say how to start and that Earshot is built in).

- README: a three-line quick start under the intro (type `toolbox`, pick tools from the numbered
  list; Earshot is built in and asked for by name). Documentation only; no plugin version change.

## Records — 2026-11-01: licence file

Trigger: external review 2026-11-01 found no licence in this repository (Creative Studio and
Open Assets already carry Apache-2.0).

- Added `LICENSE` (Apache-2.0, the same text as Creative Studio and Open Assets) and a Licence
  section in the README. It covers FrameCore Works' own files only; catalog entries keep their
  upstream licences and the Earshot engine stays MIT and outside the repository.
- No plugin version change: the packaged plugins are unchanged.

## Toolbox 1.6.1 — 2026-11-01

Trigger: live ChatGPT Work test 2026-11-01 (owner's Chrome, Toolbox 1.6.0): asked to measure
loudness, Toolbox gave Earshot's size (about 470 MB) and asked first, but did not say that the
engine lasts only for that conversation.

- The Earshot section of the index skill and `references/earshot/earshot.md` now require every
  setup question to name the size and how long the engine lasts on this host (only this
  conversation in ChatGPT Work, the Claude apps and a cloud session; installed once on the
  user's computer).
- Host rerun: NOT_RUN.

## Toolbox 1.6.0 — 2026-10-31

Trigger: owner report 2026-10-31: asked in ChatGPT Work to install `huashu-art-motion`, Work
(still on Toolbox 1.2.0) built a private plugin that rewrote the upstream's instructions and
named the owner as its author ("By Kamil Sikora") instead of alchaincyf (花叔).

- New route [ChatGPT Work: an entry as a private plugin](plugins/toolbox/skills/toolbox/references/installation.md#chatgpt-work-an-entry-as-a-private-plugin):
  a picked entry is saved as its own private plugin from the upstream's skill folders, copied
  unchanged at the reviewed commit and checked against their git blob SHAs; commands, hooks,
  MCP servers and apps are left out; programs install in the conversation when a task needs them.
- Credit: plugin name, `author`, licence, repository and version come from the upstream; the
  description opens with the author, licence and link. Never the user or FrameCore Works as
  author. ChatGPT may still show the saving account as "By ..." on a private plugin page.
- In ChatGPT Work "(Claude only)" stays only on entries with no skill folders; Codex is unchanged.
- Host runs: NOT_RUN.

## Toolbox 1.5.2 — 2026-10-31

Trigger: owner requirement 2026-10-31: even when nothing was picked at setup, a task that needs
a tool gets it installed on demand with a notice of how long it lasts.

- New index section "Installs during work": install only what the task needs (Earshot's
  engine or an installed entry's programs), announced in one line with the host's lifetime
  (this conversation in the Claude apps, a cloud session or ChatGPT Work; once on the user's
  computer in Claude Code or Codex); ask first above about 300 MB; offer a missing entry once.
- Host runs: NOT_RUN.

## Toolbox 1.5.1 — 2026-10-31

Trigger: owner requirements 2026-10-31 for the first-install list: say what can be installed,
where and for how long; let the user pick numbers or "all"; let them come back later.

- The menu opens with one line for the current host from the new "Where installs go"
  section: on the user's computer (Claude Code desktop or terminal, Codex) entries and their
  programs stay; in the Claude apps an entry turned on in Customize > Plugins stays on the
  account while programs last for the conversation; in a Claude Code cloud session and in
  ChatGPT Work programs last only for that session or conversation.
- The second block is now "Also installs programs", with the same host-specific lifetime.
- The question accepts "all" (every entry installable on this host), and the menu ends with
  "type toolbox to see this list again and add more".
- Host runs: NOT_RUN.

## Toolbox 1.5.0 — 2026-10-31

Trigger: owner report 2026-10-31: the numbered catalog menu shown in Claude web was hard to
read, and entries such as animate and motion-designer were listed as "needs your computer"
although their tools (Node, Playwright Chromium, ffmpeg, python3) install inside a session.

- New catalog menu format: two blocks, "Ready to use" and "Installs tools for this
  conversation", grouped by purpose (Design & web, Writing, Video & animation, Sound,
  Marketing, Code), one short line per entry from the new index column "Menu". The full
  descriptions, "Works in", "Use" and "Watch out" notes are shown when the user asks about
  one number.
- "Runs" values are now `ready`, `session-install` and `computer`. Re-checked every entry:
  Earshot, animate, motion-designer, brag, huashu-art-motion and rea install their tools for
  the conversation (Claude Code desktop, cloud and phone, Cowork; Earshot also in Codex and
  ChatGPT Work with public internet access on). No entry needs only a desktop computer now;
  rea's native-binary analysis still needs Ghidra, IDA or Hopper. The menu says that a
  session install lasts only for that conversation and asks before downloads over about
  300 MB.
- Removed `video-shotcraft` by owner decision: it overlaps with Creative Studio's Remotion
  and cinematography skills, and Studio already adapted its sound-timing methods. Its docs
  page is deleted; its review stays with Status: removed.
- `scripts/check_marketplace.py` checks the new Runs values and the Menu column (tests first).
- Host runs: NOT_RUN.

## Toolbox 1.4.0 — 2026-10-31

Trigger: owner decision 2026-10-31 after the catalog review of 2026-10-30: Toolbox lists only
tools that install without trouble and work on their own, with no account, no required API
key and no separate desktop app. Libraries and runtimes that install cleanly (Node, Python,
ffmpeg, a browser) and the built-in Earshot engine stay allowed.

- Removed from the marketplace: `open-design` (needs the Open Design desktop app),
  `blender-agent-skills` (needs Blender), `meta-ads-designer` (needs a fal.ai key or another
  image tool to make images).
- Removed app notes: `pixel-plugin` (paid Aseprite app, manual Claude Code-only install),
  `voicebox` (desktop app), `iso-glow` (manual archive install; the upstream archive has also
  changed since review), `ffmpeg-skill` (manual install at the pin). `apps.json` is now empty.
- Their docs pages are deleted; their reviews stay with Status: removed and a History line.
  README, the index skill and `docs/toolbox.md` are updated. Users who installed one keep their
  copy; it can no longer be installed or updated from Toolbox.
- Host runs: NOT_RUN.

## Toolbox 1.3.4 — 2026-10-31

Trigger: the 2026-10-31 Codex desktop retest of Toolbox 1.3.3 (report U4 and U14).

- Earshot light is described as about 470 MB: a light install of 1.3.3 measured 469 MB
  (venv 458 MB), not the 358 MB measured on 2026-10-30. `runtime.py` `SIZES`,
  `capabilities.json` and `docs/earshot-audio.md` agree.
- `attach-source` stages the download in a hidden temporary folder inside the runtime root,
  like `install` already did, so nothing lands in the system temporary folder.
- Verified here: two new or changed `runtime_test` cases fail on 1.3.3 and pass on 1.3.4.
  A new light install measurement and host runs: NOT_RUN.

## Toolbox 1.3.3 — 2026-10-30

Trigger: after the 1.3.2 full install on the owner's Mac mini (Apple Silicon, Python 3.12,
torch 2.6.0, transformers 4.48.3) and the model download, `earshot describe` and
`earshot match` on `selftest/test.wav` stopped with "You have to specify either text or
audios. Both cannot be none." Earshot 0.4.0 calls the CLAP processor with `audio=`
(`earshot/models/clap.py`, `_forward`); `ClapProcessor` accepts that keyword only from
Transformers 4.57.0 and before that drops it.

- `requirements/full.in` and `full.txt`: `transformers==4.57.6` (last 4.x; 5.x not reviewed
  with torch 2.6.0), `huggingface-hub==0.36.0`, `tokenizers==0.22.2` and the new
  `hf-xet==1.8.0` dependency, all hashed. The torch platform split from 1.3.2 is unchanged.
  The upstream code is not changed.
- Engine runs set `HF_HUB_CACHE` (Earshot's model folder), `HF_HOME`, `TORCH_HOME` and
  `MPLCONFIGDIR` under `<root>/cache`, so nothing writes to `~/.cache` or `~/.config`, and
  `HF_HUB_DISABLE_XET=1` keeps model downloads on plain HTTPS. `TRANSFORMERS_CACHE` is not
  set: Transformers 4.57 deprecates it and reads `HF_HUB_CACHE`.
- New `tests/earshot/transformers_compat_test.py`: the locked Transformers must be at least
  4.57 on every platform, `full.in` and `full.txt` must agree, the reviewed `clap.py` hash is
  pinned, and, in an interpreter that has the full packages, the `audio=` call Earshot makes
  must reach the feature extractor (offline, tiny local tokenizer).
- Upgrading from 1.3.2: `status` reports the old root as `unlocked_legacy` (its packages
  differ from the new lock). Install a new root with `install --tier full --yes` and reuse
  the downloaded models with `fetch-models --root <new> --from <old> --yes`.
- Verified here: the new test fails on the 1.3.2 lock with Transformers 4.48.3 and the
  owner's exact error, and passes with 4.57.6. The pinned Earshot 0.4.0 `Clap._forward`,
  text features and `AST._forward` run on random-initialised models with torch 2.6.0 and
  Transformers 4.57.6 (CLAP 1x512 audio and text, AST 1x527), and fail on 4.48.3 with the
  owner's error. `uv pip install --dry-run` with `--require-hashes` resolves every locked
  wheel for macOS arm64, Linux x86_64/aarch64 and Windows x86_64 (Linux/Windows torch from
  the CPU index unchanged and not re-fetched: the index is blocked here). Loading the real
  pinned CLAP and AST checkpoints and a real `describe`/`match`: NOT_RUN (Hugging Face is
  blocked in this session). Host runs: NOT_RUN.

## Toolbox 1.3.2 — 2026-10-30

Trigger: the owner's Earshot full install on a Mac mini (Apple Silicon, Python 3.12) on
2026-10-30 stopped with "No matching distribution found for torch==2.6.0+cpu": the full
lock pinned only the CPU-index build, which PyTorch publishes for Linux and Windows.

- `requirements/full.in` and `full.txt` split torch by platform: `torch==2.6.0+cpu` from the
  CPU index off macOS, `torch==2.6.0` with the PyPI `macosx_11_0_arm64` wheel hashes on
  macOS. Every other locked package already had a hashed macOS arm64 wheel (checked against
  PyPI for all 53 full and 37 light entries). On macOS the installer no longer adds the
  PyTorch index.
- Full install on an Intel Mac is refused before any write (PyTorch 2.6.0 has no macOS
  x86_64 wheels); the message points to `--tier light`.
- A failed install that left files in a new root now says to delete that folder or choose a
  new `--root`, and a pip failure names "no wheel for this platform" among the causes.
- `lock_pins` follows the platform markers, so lock conformance reads `2.6.0` on macOS.
- Verified here: `uv pip install --dry-run --python-platform aarch64-apple-darwin` resolves
  all 53 full packages with hashes (the 1.3.1 lock reproduces the owner's error); the cp312
  macOS torch wheel downloaded with `--require-hashes` matches its hash; pip honours the
  marker-split duplicate entries under `--require-hashes`. A real install on a Mac and full
  inference: NOT_RUN. Host runs: NOT_RUN.

## Toolbox 1.3.1 — 2026-10-30

Trigger: fresh-install test of Studio, Toolbox and Open Assets on 2026-10-30 (report
`raporty/2026-10-30-test-instalacji-trzech-pluginow.md`, items 3, 5–9).

- Earshot `envelope.py` takes the caller's `framecore-task-request/1` (`--request`) and
  `--host`/`--model`; the result no longer writes host and model as null, and a
  `--requester name@version` keeps its version. An invalid, misaddressed or contradicted
  request is refused before anything runs.
- Earshot install stages the downloaded source inside `--root`, so nothing is written
  outside the runtime root when `TMPDIR` is unset.
- Earshot light is described as about 360 MB (358 MB measured), not about 200 MB.
- Catalog: `ffmpeg-skill` lists its reviewed Codex route instead of "Claude Code only";
  `rea` gains Codex steps for its existing `.codex-plugin` package; the iso-glow review
  names its one install-time download.
- Tests resolve the macOS `/var` temp symlink, so the suite also passes on a Mac.
- Host runs: NOT_RUN.

## Toolbox 1.3.0 — 2026-10-30

Trigger: owner request 2026-10-30 (thread "Ujednolić instalację trzech pluginów z
linku"): after installing Creative Studio a non-technical user gets Toolbox's
recommendations as a numbered list, each with what it does and how it improves Studio,
split into tools that work right away in a session (chat, cloud, phone) and tools that
need the user's own computer.

- Every catalog row gains "How it helps Studio" and "Runs" (`session` or `computer`);
  `scripts/check_marketplace.py` fails when either is missing (three new tests).
- The `toolbox` skill's reply format is now that numbered two-group list ending with
  "Which numbers do you want?", in plain words; a new section installs the picked numbers
  per host, including the Claude Code cloud-session case (container only; keep it through
  claude.ai Customize > Plugins). In ChatGPT Work and Codex third-party entries without a
  reviewed route stay listed as "(Claude only)".
- `references/installation.md` and `INSTALL.md` describe the repository as public (the
  private-repository sentence was stale since 2026-10-30).
- Host runs: NOT_RUN.

## Toolbox 1.2.5 — 2026-10-30

Trigger: right after saving Toolbox 1.2.4 in ChatGPT Work (owner's screenshot,
2026-10-30), Work started downloading and analysing the third-party catalog entries
to "adapt" Claude packages to the Work format.

- The `toolbox` skill, `references/installation.md` and `CHATGPT_INSTALL.md` now say
  plainly: installing Toolbox ends with the readback; never inspect, download, convert,
  repackage or adapt a catalog entry for another host; an entry without its own reviewed
  package for Work or Codex is listed as Claude-only. Toolbox never rebuilds upstream code.

## Toolbox 1.2.4 — 2026-10-30

Trigger: the owner's ChatGPT Work installation attempt on 2026-10-30 (Toolbox at
`133edbb`) stopped: Plugin Creator's `create_plugin` takes only a ZIP path in code
execution, code execution has no network and the GitHub connector writes no files.

- `CHATGPT_INSTALL.md` "Update without a ZIP": the model writes each file read through the
  connector into code execution, checks every git blob hash in one cell that then builds
  the ZIP, and calls `create_plugin` or `update_plugin` with that archive. The owner is
  never asked for a file.
- A Work installation without network may leave out the Earshot hash locks
  `requirements/light.txt` and `full.txt` (230 KB; 29 files and 150 KB remain). The
  launcher handles that: `install` names the missing locks and stops before any download,
  and `status` reads the pinned versions from the `.in` files. New Earshot test for it.
- Hosted run: NOT_RUN.

## Toolbox 1.2.3 — 2026-10-29

Trigger: the owner's claude.ai marketplace sync at `47e9378` skipped two plugins and
reported five warnings.

- `ffmpeg-skill` and `pixel-plugin` move from the marketplace to app notes at the same
  pins: both upstreams ship a top-level `bin/`, which claude.ai and Cowork refuse, and no
  upstream commit drops it (`ffmpeg-skill` main at `432cc1b` still has `bin/install.js`).
  They stay in the catalog with manual Claude Code install steps (a clone at the pin added
  as its own marketplace), tested in an isolated Claude Code config. 20 tools plus the
  index: 21 marketplace entries; four app notes.
- The `toolbox` skill description is shortened to 1,018 characters (claude.ai cuts at 1,024).
- `scripts/check_marketplace.py` now fails when a skill under `plugins/` has a description
  over 1,024 characters or with angle brackets.
- Not fixed here, upstream only and harmless: `motion-designer`'s `plugin.json` carries a
  `$schema` key (claude.ai drops it) and `hallmark`'s skill description contains
  placeholders such as `<path>` (claude.ai strips the brackets). Both plugins sync and work.

## Toolbox 1.2.2 — 2026-10-29

- App note `scenario-kinetic-film` removed (owner decision 2026-10-29): it needs a Scenario
  account, so Toolbox no longer recommends it. Its review is kept with `Status: removed`;
  its docs page is deleted. Creative Studio 1.155.0 carries its best knowledge as Studio's
  own kinetic film kit, written from scratch.

## Records — 2026-10-29: old Earshot Audio plugin retired

- Owner decision 2026-10-29 (stage 6b of the Earshot migration): every installed copy of
  the separate `earshot-audio` plugin is retired. [Retirement steps](docs/earshot-audio.md#retiring-installed-copies-owner-decision-2026-10-29)
  per host (Claude Code, Claude apps, ChatGPT Work release `plugins_6ada290e…`, Codex
  native entry); the owner runs them, the engine runtime folder stays. Install guides
  point to them. No plugin package changed, so no version bump.

## Toolbox 1.2.1 — 2026-10-29

- New app note `scenario-kinetic-film` (owner decision 2026-10-29): Scenario's kinetic-type
  film skill, a skill archive from scenario.com pinned by SHA-256 `2217ab5dbd452185a5c3c1509994da46b1ac20d2ebeaa888536244372ce73ebf`.
  Listed for discovery with manual install steps; not a marketplace entry (no Git repository,
  no code licence in the archive, unpinned Playwright install upstream). No upstream code copied.

## Toolbox 1.2.0 — 2026-10-29

Toolbox becomes the single place for the tools Creative Studio used to recommend
(owner decision 2026-10-29: move the recommended repositories from Studio to Toolbox):

- Six new marketplace entries, pinned to the commits Studio reviewed: `pixel-plugin`,
  `taste-skill`, `hairline`, `huashu-art-motion`, `anatomy` (Creative) and `rea`
  (Dev tools; our own wrapper `plugins/rea` with its own skill and the pinned
  `rea-agents@6.5.0` MCP server, because the upstream skill runs `@latest` and `setup`).
- Two app notes in the new `plugins/toolbox/apps.json`: `voicebox` and `iso-glow`
  (archive pinned by SHA-256). They are listed in the index with manual install
  steps and are never marketplace entries.
- Rejected by the reject gate (default telemetry, found in code review): `upscayl`
  (PostHog on launch) and `opencreator` (opt-out usage reports). Their reviews are
  kept with `Status: rejected`.
- Seven tools Studio also recommended were already here (`animate`,
  `motion-designer`, `meta-ads-designer`, `logo-design`, `antislop`, `hallmark`,
  `open-design`); Toolbox's pins stay the source of truth.
- Not moved, by owner decision: VoxCPM, OmniVoice, MOSS-TTS, MOSS-TTSD,
  MoneyPrinterTurbo, Agent Reach and Adobe Skills (removed from recommendations).
- Check: `scripts/check_marketplace.py` validates app notes (category, pin, review
  `Kind: app` and `Pin:`, docs, index row, no marketplace duplicate), with tests.
- Install test: all six new entries installed in an isolated Claude config and their
  skills were listed in a headless session; MCP servers were not started (NOT_RUN).

## Toolbox 1.1.0 — 2026-10-29

Earshot becomes a capability built into Toolbox (owner decisions D-1..D-8):

- Launcher, locks, pins and attribution move to `plugins/toolbox/capabilities/earshot/`;
  instructions to the Toolbox skill's `references/earshot/`; tests to `tests/earshot/`.
- The separate `earshot-audio` plugin and its marketplace object are removed in this
  release. The catalog name, review and docs stay; the index lists it as built in.
- Launcher: Toolbox version and `toolbox/earshot:` messages; `status` reports
  `lock_conformance` and read-only `candidates`; new `unlocked_legacy` state with
  `--allow-unlocked`; `fetch-models --from` (model reuse, no download) and
  `attach-source` (verified `upstream/` only), both plans until `--yes`.
- New `envelope.py` writes a validated `framecore-task-result/1`; new
  `capabilities.json` and the shared contract schema (SHA-256 `e7cc0f4e…897a`).
- Source-record outputs are refused anywhere inside the Toolbox plugin.
- Checks: the index may list built-in capabilities; the package check validates
  `capabilities.json` and the schema hash. CI runs the Earshot tests on Python 3.12.

## Toolbox catalog 1.0.3 — 2026-10-28

Owner-approved complete removal (historical record):

- `archify`.
- `hud`.
- `linkedin-agent`.
- `notfair`.
- `planning-with-files`.
- `ponytail`.
- `wondelai-code-craftsmanship`.
- `wondelai-marketing-cro`.
- `wondelai-metaskills`.
- `wondelai-product-innovation`.
- `wondelai-product-strategy`.
- `wondelai-sales-influence`.
- `wondelai-strategy-growth`.
- `wondelai-systems-architecture`.
- `wondelai-team-motivation`.

Delete all 30 dedicated docs/reviews, their catalog rows and detail sections,
and the repository's sole dedicated environment setting. Preserve the independent
work rules. The owner explicitly overrides review retention for this list only.
The marketplace now has 17 tools plus its index (18 entries); all surviving tool
objects, pins and packages remain unchanged. In particular, the retained UX entry
keeps its shared Wondelai source and skill list.

Adopt the owner's prospective admission rule: tools, assets and repositories must
have fully demonstrated, concrete benefit to FrameCore repositories, recorded in
the review template. Global/client installations and user data are untouched.
See the [complete handover](docs/handover-claude-code-2026-10-28.md) for configuration
scope, verification, retained tools and pending hosted synchronization.

## Toolbox catalog 1.0.2 — 2026-10-28

- Add the owner's selected `ffmpeg-skill` entry as a separately installed upstream
  plugin pinned to `1ae1bdf1ca0adbb1606fbca493948b1bbb2f83ff` (2.17.3, MIT).
- Record isolated installer and synthetic runtime evidence alongside per-host
  installation gaps; no FFmpeg engine, speech model or MCP server is installed
  merely by installing this catalog.

## Toolbox catalog 1.0.1 / Earshot Audio 1.2.0 — 2026-10-28

- Add the independently installable FrameCore Works Earshot adapter to the Creative category.
- Preserve the pinned upstream engine, move original source resources outside the repo and lock dependency setup.
- Support the Earshot bundle in the Codex native-entry helper and test it without sibling plugins.
- Keep input/output handoffs generic; cross-plugin orchestration belongs to Creative Studio.

## Toolbox catalog 1.0.0 — 2026-10-28

- Preserve the existing Claude marketplace and all 30 third-party entries.
- Add portable and Codex compatibility manifests to the existing `toolbox`
  plugin; synchronize its Claude manifest and marketplace version.
- Make catalog instructions host-aware and distinguish the catalog's
  portability from each third-party tool's independently verified support.
- Add deterministic single-plugin packaging and a native Codex entry backed
  by the complete bundle, with receipt verification and conflict preservation.
- Add per-host installation guides, distribution tests and CI.
- Keep Studio orchestration and sibling plugins independent of Toolbox.

Earlier unversioned catalog history remains in Git and the per-entry reviews.
