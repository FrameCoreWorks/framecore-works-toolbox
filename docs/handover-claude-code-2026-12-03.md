# Handover 2026-12-03: Toolbox 1.19.0 (sound-effect screen and master loudness gate)

Baseline: `main` a9d01c4 (Toolbox 1.18.3). Owner OK on 2026-12-03 for two waiting items: "odsiew SFX Toolbox"
and "pomiar głośności".

## What was done

- `plugins/toolbox/capabilities/earshot/scripts/audio_gate.py` with `screen`, `master` and `loudnorm-check`
  (see the CHANGELOG entry and `references/earshot/earshot.md`, section 4). ffmpeg only.
- Tests: `tests/earshot/audio_gate_test.py` (generated tones and noise; CI installs ffmpeg).

## Where each item lives

- Sound-effect screen: Toolbox (Earshot). Open Assets downloads packs; Toolbox screens them; FrameMotion keeps
  its own Earshot copy and sound bank (owner decision) and can call this script from an installed Toolbox.
- Loudness measurement of masters: the gate is in Toolbox (`audio_gate.py master`). The render that sets
  loudness is FrameCut's `fc_render.py` (two-pass loudnorm, `linear=true`): it must also read the second pass's
  `normalization_type` and report `dynamic`. That is a FrameCut change, done after the parallel FrameCut thread
  of 2026-12-03 merges (same files and version numbers); see FrameCut's CHANGELOG for its status.
- The process rule ("every master, also from a generator or another tool, is measured: -14 LUFS, TP <= -1 dBTP,
  before delivery") belongs in the owner's working rules (project files `zasady-studio-3-dzwiek-tekst.md` and
  the Mac compendium), not in this repository.

## Open

- Thresholds (65% under 150 Hz, 35% over 8 kHz, 1.2 s / 2.5 s) are starting values from generated audio; tune
  them on real packs when a false reject shows up.
- Creative Studio pins Toolbox through its marketplace; bump that pin in order with other threads.
