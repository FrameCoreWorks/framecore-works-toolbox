# FrameCore Works Toolbox

A checked list of extra tools for **Claude, Codex and ChatGPT**, maintained by FrameCore Works. Type `toolbox` and you get a numbered list of plugins for design, writing, video, marketing and code; you say which numbers you want, and the assistant adds them. Every tool works without an account and without a required API key.

**Current plugin version: 1.25.2.** Toolbox works on its own. It is also a companion of [FrameCore Works Creative Studio](https://github.com/FrameCoreWorks/framecore-works-creative-studio), which hands it sound work through the shared `framecore-task-result/1` contract.

**Install:** paste this repository's link into your assistant and ask it to install Toolbox; see [Install](#install) for each host.

## What is inside

- **Earshot, built in.** It measures how loud a film or a track is, finds clipping, hum and noise, helps to choose a sound effect, and checks that sounds land on the right frame. Ask for example: "check the loudness of this file with Earshot". The first use installs its engine, after your yes.
- **A catalogue of checked plugins.** Each one was read before it was listed, is fixed to one exact version and has its own review. Installing Toolbox shows you the list; it installs none of them until you pick.

Motion graphics tools live in [FrameMotion](https://github.com/FrameCoreWorks/framemotion), and free photos, music and sounds come from [FrameCore Open Assets](https://github.com/FrameCoreWorks/framecore-open-assets).

## The catalogue

### Creative

| Name | Upstream | Commit (version) | What it is for | Chat / Cowork / Claude Code | Notes | Review |
| ---- | -------- | ---------------- | -------------- | --------------------------- | ----- | ------ |
| earshot-audio | [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) | `591fa3e` (engine 0.4.0; built into Toolbox 1.1.0) | Local audio measurements, sound kits and soundtracks from supplied recordings. Built into the `toolbox` plugin; no separate install. | built in; fresh host activation NOT_RUN | [docs](docs/earshot-audio.md) | [review](reviews/earshot-audio.md) |
| logo-design | [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | `7340903` (1.4.5) | logo design from brief to SVG and brand guidelines | skill / skill + scripts / skill + scripts | [docs](docs/logo-design.md) | [review](reviews/logo-design.md) |
| hallmark | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | `04977e1` (2.0.0) | web pages and app UI that do not look AI-generated | skill / skill + scripts / skill + scripts | [docs](docs/hallmark.md) | [review](reviews/hallmark.md) |
| nateherk-design | [nateherkai/scroll-craft](https://github.com/nateherkai/scroll-craft) | `75d81f7` (0.3.1) | Builds premium scroll-driven websites (scrollytelling, motion, typography), optional kie.ai images. | skill / skill / skill | [docs](docs/nateherk-design.md) | [review](reviews/nateherk-design.md) |
| sepia | [Nanako0129/sepia](https://github.com/Nanako0129/sepia) | `c2d7c3d` (0.14.0) | Removes AI patterns from fiction and professional prose without changing what it says. | skills / skills / skills | [docs](docs/sepia.md) | [review](reviews/sepia.md) |
| wondelai-ux-design | [wondelai/skills](https://github.com/wondelai/skills) | `c172996` (1.8.0) | UX and UI design skills. | skills / skills / skills | [docs](docs/wondelai-ux-design.md) | [review](reviews/wondelai-ux-design.md) |
| taste-skill | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | `f6b7657` (2.5.1) | Art direction for landing pages, product pages, dashboards and app screens, with openly licensed pictures and a real-browser check. | skill / skill + scripts / skill + scripts | [docs](docs/taste-skill.md) | [review](reviews/taste-skill.md) |
| pinterest-references | [terryso/mcp-pinterest](https://github.com/terryso/mcp-pinterest) | `7a6667d` (1.2.0; our wrapper `plugins/pinterest-references`) | Moodboards and style, typography and composition references from public Pinterest pins, saved with pin link and author. **References only, not assets.** Needs Google Chrome and Node.js (npx). Explicit opt-in: Pinterest's terms restrict automated collection, so keep searches small. | skill (no search) / Unknown / skill + MCP | [docs](docs/pinterest-references.md) | [review](reviews/pinterest-references.md) |
| pdf-design | [Georgi45/pdf-design](https://github.com/Georgi45/pdf-design) | `a4d5444` (1.2.0) | Client-ready PDFs designed page by page: offers, reports, one-pagers and 16:9 decks, with a check of every page. | skill / skill + scripts / skill + scripts | [docs](docs/pdf-design.md) | [review](reviews/pdf-design.md) |
| rife-interpolate | [TNTwise/rife-ncnn-vulkan](https://github.com/TNTwise/rife-ncnn-vulkan) | `5eea93c` (20250112; our wrapper `plugins/rife-interpolate` 1.1.1) | Smoother video (24/30 to 60 fps), slow motion and filled-in low-frame-rate renders with RIFE on your graphics card. Downloads the pinned program once after your yes. | skill (no run) / Unknown / skill + script | [docs](docs/rife-interpolate.md) | [review](reviews/rife-interpolate.md) |

### Dev tools

| Name | Upstream | Commit (version) | What it is for | Chat / Cowork / Claude Code | Notes | Review |
| ---- | -------- | ---------------- | -------------- | --------------------------- | ----- | ------ |
| antislop | [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) | `5ca57fe` (3.2.23) | rules against generic AI output in UI, copy and code; contrast checker | skills / skills + MCP / skills + MCP | [docs](docs/antislop.md) | [review](reviews/antislop.md) |
| web-quality-skills | [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) | `afa8da9` (2.0.0) | Web quality checks from Lighthouse and Core Web Vitals: speed, accessibility, best practices. | skills / skills / skills | [docs](docs/web-quality-skills.md) | [review](reviews/web-quality-skills.md) |
| rea | [morluto/rea](https://github.com/morluto/rea) | `5e30969` (6.5.0) | Reverse engineering of apps, sites and binaries you may analyse, each finding with its evidence, through a pinned local MCP server. | skill / skill + MCP / skill + MCP | [docs](docs/rea.md) | [review](reviews/rea.md) |

### Marketing & growth

| Name | Upstream | Commit (version) | What it is for | Chat / Cowork / Claude Code | Notes | Review |
| ---- | -------- | ---------------- | -------------- | --------------------------- | ----- | ------ |
| marketing-skills | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `e85f3cb` (2.13.0) | 52 marketing skills: CRO, copywriting, SEO, email, analytics and launch. | skills / skills / skills | [docs](docs/marketing-skills.md) | [review](reviews/marketing-skills.md) |

**Good to know before you add one.** Most entries are instructions with local scripts. These reach further:

- `antislop`, `rea` and `pinterest-references` start a local helper program (an MCP server); `pinterest-references` opens Google Chrome in the background to search Pinterest.
- `taste-skill` can guide page design in chat. Its browser checks need Node 22 or newer and a local browser. In Claude Code its finishing check runs when Claude stops while the skill is loaded.
- `pdf-design` can plan pages in chat. Printing requires Node 22 or newer and a [supported browser](docs/pdf-design.md#setup-after-install). It identifies itself as a browser when it downloads a Google font or reads a brand site.
- `rife-interpolate` downloads its program (about 830 MB, once) after your yes.
- `nateherk-design` and `hallmark` can order pictures from a paid service, only when you give them your own key.

## Install

Paste this into your assistant:

```text
Install FrameCore Works Toolbox for me from
https://github.com/FrameCoreWorks/framecore-works-toolbox
Read its installation guide for this app first, then explain each step in plain words.
```

| Where you work | Guide |
| --- | --- |
| Claude Code and the Claude apps | [Claude installation](docs/install.md) |
| Codex | [Codex installation](CODEX_INSTALL.md) |
| ChatGPT | [ChatGPT installation](CHATGPT_INSTALL.md); it needs OpenAI's Plugin Creator first ([one-time step](CHATGPT_INSTALL.md#before-you-start-install-plugin-creator-one-time)) |

**Do you use Creative Studio?** Then take Toolbox from Studio's marketplace: Claude Code installs it together with Studio (`toolbox@framecore-works`), and in the Claude apps you turn it on there. Add this repository's marketplace only to pick tools from the catalogue, and do not install `toolbox` from it a second time.

In the Claude apps: **Customize > Plugins > Add > Add marketplace**, enter `FrameCoreWorks/framecore-works-toolbox`, then add the plugins you want. In a terminal:

```bash
claude plugin marketplace add FrameCoreWorks/framecore-works-toolbox
claude plugin install <name>@framecore-works-toolbox
```

## How a tool gets on the list

Its source is read at one exact commit: licence, what it installs and writes, what it sends out, what it changes. Tools that send data by default, need an account, install unpinned code or act without asking are refused. The result is in [reviews](reviews/), including tools that were later removed. This repository holds no code of the listed tools.

## Start here

- [The skill](plugins/toolbox/skills/toolbox/SKILL.md) and [Earshot's instructions](plugins/toolbox/skills/toolbox/references/earshot/earshot.md)
- [Changelog](CHANGELOG.md), [what was tested where](docs/verification.md) and [architecture](docs/architecture.md)
- [Development rules](CLAUDE.md), [contributing](CONTRIBUTING.md) and the latest [handover](docs/handover-claude-code-2026-12-23.md)

## Licence

FrameCore Works' own files are [Apache-2.0](LICENSE). Every listed tool keeps its own licence, shown in its review; the Earshot engine is MIT (Leon Lin) and is installed separately, never copied here.
