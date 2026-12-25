# Install Toolbox in Codex

Obtain this public repository through an authorized GitHub connection at a
resolved full commit. `plugins/toolbox/` is the complete portable package and
also includes `.codex-plugin/plugin.json` for compatible local plugin clients.
Use the actual host's documented local plugin route when available; do not
invent CLI commands or install both routes for the same user/scope.

## Plugin route (recommended where Codex has a plugin manager)

Check the user's ChatGPT Work account, enabled plugins and native skills first. Account copies can be absent from `codex plugin list`. Keep one route per plugin. If a copy exists, update it through its current route. Inspect local edits and get the user's approval before removing a duplicate.

Check `codex plugin marketplace --help` for plugin management. If Toolbox is missing and installation is authorized, use one route.

- With Creative Studio, use Studio's `framecore-works` marketplace. Add it only if missing.

  ```sh
  codex plugin marketplace add FrameCoreWorks/framecore-works-creative-studio
  codex plugin add toolbox@framecore-works
  ```

- For Toolbox alone, use its own marketplace.

  ```sh
  codex plugin marketplace add FrameCoreWorks/framecore-works-toolbox
  codex plugin add toolbox@framecore-works-toolbox
  ```

Update through the selected marketplace with `codex plugin marketplace upgrade <marketplace>` and the matching `codex plugin add`. Confirm that the plugin is enabled and `toolbox:toolbox` is readable in a new session. Toolbox's own marketplace also lists third-party entries. Install only those with a documented Codex route, without adding a second Toolbox.

## Native entry with the complete bundle

The same direct-source pattern used by Creative Studio is available without
requiring a local plugin installer. Python 3.10+ is sufficient. On the user's
installation request, resolve the actual Codex skill scope (`.agents/skills`
for the selected project or `~/.agents/skills` for the user) and a persistent
bundle location outside every skill-discovery root. Inspect active scopes for
an existing `toolbox` skill/plugin first. Preserve existing or edited content.

The assistant substitutes absolute paths and the verified source commit:

```sh
python3 scripts/install_codex.py plan --skills-dir "<skills-dir>" --bundle-dir "<bundle-dir>" --source-commit "<40-character-commit>"
python3 scripts/install_codex.py install --skills-dir "<skills-dir>" --bundle-dir "<bundle-dir>" --source-commit "<40-character-commit>"
python3 scripts/install_codex.py verify --skills-dir "<skills-dir>" --bundle-dir "<bundle-dir>" --source-commit "<40-character-commit>"
```

The helper makes no network requests. It copies the entire catalog package,
creates one native `toolbox` entry pointing to the bundled skill, and records
file hashes and source commit. `plan` writes nothing. Existing conflicting or
partial installations are rejected. Identical repeats are read-only. The helper
checks its selected scope; the assistant checks other scopes and active plugins.

After saved-file verification, refresh the actual Codex skills view or start a
new session and invoke Toolbox. A receipt proves file installation, not host
activation. This fallback exposes the catalog skill, not a hosted plugin UI.

Update: inspect local edits, preserve them, choose a new versioned bundle path
and replace only the previously installed entry under the user's update request.
This helper deliberately does not overwrite an installation. Remove only the
verified `toolbox` entry and its bundle after checking the receipt and local edits.
Third-party plugins and their data are separate installations.

## Earshot Audio

Earshot is built into the Toolbox bundle since 1.1.0; the `toolbox` entry and
its bundle carry it, so there is no separate `--plugin earshot-audio` install.
An older native `earshot-audio` entry is retired (owner decision 2026-10-29);
remove it after checking its receipt ([retirement steps](docs/earshot-audio.md#retiring-installed-copies-owner-decision-2026-10-29));
its runtime folder is separate and stays. This installs no engine or model weights.
See [Earshot setup](docs/earshot-audio.md) for the separate runtime plan.
