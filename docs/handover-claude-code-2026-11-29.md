# Handover 2026-11-29: Toolbox 1.16.0 to 1.18.3

## Releases since the last handover (1.15.1)

- 1.16.0 and 1.17.0 (2026-11-17): every motion graphics entry and the reel style packs moved to FrameMotion; their reviews stay with `Status: removed`.
- 1.18.0 to 1.18.2 (2026-11-27): new Creative entry `rife-interpolate` (TNTwise/rife-ncnn-vulkan `5eea93c`, wrapper 1.1.1), its cloud path and the Mac `-fps_mode passthrough` fix; Mac GPU run in `docs/verification.md`.
- 1.18.3 (2026-11-29): audit fixes (see CHANGELOG): README pin check, CI hardening and `claude plugin validate`, `license` fields, English starter prompt, Pinterest opt-in and terms warning, one install route for Studio users.

## State

- 13 marketplace entries (index plus 12), Earshot built into `toolbox`, `apps.json` empty since 1.4.0.
- Studio 1.180.7 and later installs Toolbox from Studio's marketplace (`toolbox@framecore-works`, unpinned `git-subdir`); this marketplace stays for catalog entries and Toolbox alone.

## Open

- `pinterest-references`: npx resolves the upstream's caret dependency ranges at start; a lockfile through a wrapper install step was proposed by the audit and is not built (owner decision needed, since it changes the wrapper's install).
- Remote branches left from merged or abandoned work: deletion stays with the owner.
