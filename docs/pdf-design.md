# pdf-design: install notes

- Upstream: https://github.com/Georgi45/pdf-design
- Pinned commit: a4d5444997a1912c13927a3bc08e5f133b29ba94 (version 1.2.0)
- Review: [reviews/pdf-design.md](../reviews/pdf-design.md)

## Install

See [install.md](install.md). Plugin id: `pdf-design@framecore-works-toolbox`.

## Setup after install

None beyond Node 22 or newer and a local Chrome, Chromium, Edge or Brave (`CHROME_PATH` picks one). No packages, account or key.

## What works where

| Component | Chat | Cowork | Claude Code |
| --------- | ---- | ------ | ----------- |
| Skill `pdf-design` | yes | yes | yes |
| Scripts (print, fonts, brand) | Unknown | Unknown (needs Node and a browser) | yes |

## Use

Ask for an offer, report, one-pager or 16:9 deck as PDF, or `/pdf-design:pdf-design`. Give the facts and prices; add a brand file or site address if there is one. The PDF comes with a `<name>-review` folder of page images; printing again replaces that folder.

Claude may download a Google font for a design. That request, and reading a brand site you name, use a Chrome-like user agent. Say "bundled fonts only" to avoid the download. Downloaded fonts sit in the plugin's cache and are lost when the plugin updates.

## Full removal

Remove it in Customize > Plugins, or run `claude plugin uninstall pdf-design@framecore-works-toolbox`. Your PDFs, HTML sources and review folders stay in your project.
