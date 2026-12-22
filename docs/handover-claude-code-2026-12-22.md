# Handover, Claude Code, 2026-12-22

Toolbox 1.20.0 adds the Earshot sound map (CHANGELOG, `docs/verification.md`).

- The map's schema name is `framecore-sound-map/1`. Its `music` field is an unchanged `framecore-music-map/1`, so a reader
  of music maps only has to unwrap that field. FrameCut and FrameMotion read it in their own releases and work without it.
- `music_map.py` belongs to FrameCut. Change it there, copy it here and to FrameMotion, and update the hash in
  `tests/earshot/sound_map_test.py`.
- FrameMotion bundles its own copy of the Earshot adaptation: a change here goes there next, with its source manifest.
- Known limits worth work only on a real report: quiet music under a voice, singing read as voice over music, long echo
  times, hum far under a voice.
- NOT_RUN: macOS, human listening, a client film.

## Toolbox 1.21.0

`hallmark` and `sepia` updated. Waiting for the owner: `taste-skill` 2.6.0 (bada7b7), `marketing-skills` 2.14.65
(52e78c7), `antislop` 4.1.4 (39f240b); reasons in the CHANGELOG. Candidates for new entries were reviewed as data and
are listed for the owner outside the repository; none is added without a yes.

## Toolbox 1.22.0

`pdf-design` added with a bounded user-agent exception (CLAUDE.md, reject gate). On update, recheck `fonts.mjs` and
`brand.mjs` first. The three held updates above still wait for the owner.
