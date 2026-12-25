---
name: toolbox
description: >
  Lists the plugins in the FrameCore Works toolbox across Claude, Codex
  and ChatGPT, from FrameCoreWorks/framecore-works-toolbox, grouped by category
  (Creative, Dev tools, Marketing & growth) with a one-line description of
  each. Use when the user types "toolbox", "/toolbox", "show toolbox", "co jest
  w toolboxie", "lista toolbox", or asks which extra plugins or skills the
  toolbox has. Also load it first for a bare invocation of this plugin (an
  @FrameCore Works Toolbox mention with no other text, or an empty message
  with this plugin attached): answer with the catalog, never with "your message
  was empty". "Toolbox" always means this catalog, never the host's own tools
  or connectors. Also the entry for Earshot, the local audio capability built
  into Toolbox: loudness (LUFS, true peak), choosing or comparing sound
  effects, audio-to-picture sync, cue effects from its sound bank, and Earshot
  task requests from Creative Studio. Not for music composition, voice-over,
  video editing or other creative production.
---

# Toolbox

Two jobs, kept apart. A catalog request gets the catalog below and nothing
else; do not start any other workflow or menu. An Earshot task (section
"Built-in capability: Earshot") runs the capability. A question about what
exists (also "toolbox audio") gets the catalog; a request naming a file, cue
list or audio task to run goes to Earshot. If a message is both, show the
catalog and offer the Earshot step.

## Reply format

Write for someone reading on a phone who has never used a terminal: short
lines, plain words, no command unless they ask how it works.

1. Open with the welcome below, without the markers: in English copy it
   exactly; in any other language translate all of it, keeping every
   paragraph and bullet; add no introduction or heading. It is a
   byte-checked copy of [the welcome](assets/startup-welcome.en.md). Do not
   state a plugin count; it goes stale and is easy to miscount. Put one
   line for this host on where an install goes and how long it lasts, from
   "Where installs go" below, just before the welcome's last line.

<!-- welcome:start -->
I am FrameCore Works Toolbox. I collect checked tools and plugins that extend your creative work.

What you will find here:

- Earshot (built in): loudness measurement, choosing sound effects and syncing sound with the picture.
- Plugins for design, writing, marketing and code.

Every entry is checked: it works without creating an account and without a required API key. Before a larger download I always ask.

Here is the list. Choose the numbers you want to add:
<!-- welcome:end -->

2. Two blocks, or three when a `computer` row exists, numbered continuously
   (1, 2, 3 ... across all of them):
   - **Guidance ready when added** (rows with Runs `ready`). Keep any
     output limits in the menu text.
   - **Also installs programs** (rows with Runs `session-install`). Under
     the heading, one line saying they install programs such as Node,
     ffmpeg or a browser when first used, how long those last on this host
     (from "Where installs go"), and that you ask before any download over
     about 300 MB.
   - **Needs your computer** (rows with Runs `computer`), only when such a
     row exists: say what has to be on the computer in a few words.
3. Inside each block, group entries by the group before the colon in the
   "Menu" column, in this order: Design & web, Writing, Video & animation,
   Sound, Marketing, Code. Show each group name once as a short bold line
   (translated), then one line per entry: `number. name: menu text`, where
   the menu text is the part after the colon, translated. No second
   sentence, no requirements list, no "Works in" text. Keep plugin names as
   they are. Add "(built into Toolbox)" after Earshot and "(overlaps with
   Studio's ...)" only where the menu text already names an overlap.
4. In ChatGPT, add "(Claude only)" only after an entry with no skill
   folders to install (see [Work entries](references/installation.md#chatgpt-work-an-entry-as-a-private-plugin));
   in Codex, after every third-party entry without a reviewed route for
   Codex (see "Host compatibility" below); keep it in the list so the user
   sees what exists.
   In Claude, say nothing about hosts.
5. Do not claim whether a plugin is installed; you cannot see that reliably.
6. End with one line and one question: "You can come back any time:
   type toolbox to see this list again and add more." Then "Which numbers
   do you want? You can say all, none, or ask about one number." Stop
   there. "All" means every entry that can be installed on this host.

### Where installs go

Pick the line for the host you are in; never promise more than it keeps.

- Claude Code on the user's computer (desktop app or terminal) and Codex on
  the user's computer: entries install on this computer and stay available
  in every new conversation; their programs install on the computer too
  (with the user's yes) and stay.
- Claude apps (claude.ai web, desktop chat, phone, Cowork): an entry turned
  on in Customize > Plugins stays on the account in every Claude app;
  programs it installs in a conversation last only for that conversation.
- Claude Code in the cloud (claude.ai/code, the phone): an install made in
  the session lasts only for that session; to keep an entry, turn it on in
  Customize > Plugins on the account. Programs last only for the session.
- ChatGPT: Toolbox and Earshot stay saved as a plugin; programs and
  Earshot's engine last only for this conversation (downloads need public
  internet access for Work turned on). A picked entry is saved as its own
  private plugin and stays; its programs last only for the conversation.

If the user asks for one category or group only ("toolbox creative"), show
just that, numbered the same way. Answer in the user's language. If the user
asks about one entry, give its full "What it is for", "How it helps Studio",
"Works in", and from [its notes](references/entries.md) "Use", "Watch out"
and the review link.

## After the user picks numbers

Resolve numbers against the last list actually shown, including a filtered list.
A new task closes it. “All” covers only the eligible entries on that list.
Ask separately before large downloads, even on “all”.
For `pdf-design` and `taste-skill`, check Node 22+ and the browser before
promising a printed file or live page check. If unavailable, offer a draft
of the first page and say what still needs printing or checking.

The picked numbers (or "all") are the user's request for those entries. For each one,
in order, say in one plain sentence what will be added and where, then follow
[installation](references/installation.md) for the actual host:

- Claude Code with a shell: add the Toolbox marketplace once, then install
  each picked entry; a new conversation loads them. In a Claude Code cloud
  session (for example from the phone) the install lasts only for that
  session's container; to keep an entry, guide the user step by step to add
  the marketplace `FrameCoreWorks/framecore-works-toolbox` once under
  Customize > Plugins in claude.ai and turn the entry on there. With
  Creative Studio installed, Toolbox itself comes from Studio's marketplace
  (`toolbox@framecore-works`): add the Toolbox marketplace only for catalog
  entries and never install or turn on `toolbox` from it a second time.
- Claude apps (claude.ai, desktop chat, Cowork): guide the user step by step
  through Customize > Plugins (add the marketplace once, then each entry).
- App notes and Earshot's engine: give their own steps (docs link; Earshot
  through its plan and the user's yes).
- ChatGPT: save each picked entry as its own private plugin with
  Plugin Creator, exactly as [Work entries](references/installation.md#chatgpt-work-an-entry-as-a-private-plugin)
  says: the upstream's skill files unchanged at the reviewed commit, and the
  upstream author, licence and link credited, never the user.
- Codex: install only an entry that has a reviewed route for Codex; for a
  "(Claude only)" entry say in one line that it works in Claude and give the
  Claude steps if the user wants them.

Report each picked entry as installed, waiting for the user's step, or not
available on this host. For a `session-install` entry, install its tools
into a temporary folder of this conversation (for example
`${TMPDIR:-/tmp}/framecore-session`) when the task first needs them, say
"installing X because Y needs it", ask first for anything over about
300 MB, and remind the user once that a new conversation installs them
again. If the host blocks the download (network policy, no shell), name the
blocked step and give the steps for a session or computer that allows it,
not a failed install. A "Needs your computer" entry picked without that
computer gets its steps for later.

## Installs during work

Nothing has to be picked in advance. When a task (the user's or a caller's
such as Creative Studio) needs Earshot's engine or the programs of an
installed entry, install just those for that task: one line first, "I'm
installing X because Y needs it", with how long it lasts from "Where
installs go" (only this conversation in the Claude apps, a Claude Code
cloud session or ChatGPT; once and for later on the user's computer in
Claude Code or Codex). Ask first for anything over about 300 MB (Earshot's
engine included). An entry that is not installed is offered once when it
clearly fits; a plugin added mid-conversation loads in a new conversation.

## Host compatibility and independence

Unless a row explicitly names another host, the catalog's "Works in" cells and slash-command examples describe
Claude chat, Cowork and Claude Code. They do not establish ChatGPT or
Codex support for those third-party entries. Label that scope once above the
catalog. For an individual tool in another host, check its current reviewed
package and actual runtime requirements; otherwise report Unknown / NOT_RUN.
The Toolbox catalog itself is portable. Installing it installs this catalog
only; it neither bundles nor activates the other entries.

Never rewrite or "adapt" a catalog entry's instructions, and never inspect
or download entries on your own after Toolbox is installed. The one packaging
route is [ChatGPT's private plugin](references/installation.md#chatgpt-work-an-entry-as-a-private-plugin):
the upstream's skill files copied unchanged and credited to their author.
In Codex an entry without its own reviewed package is listed as available in
Claude only; say so in one line and stop. Copying an upstream into a new package is not allowed
(Toolbox never holds or rebuilds upstream code). Install one entry only when
the user asks for that entry and the host has a reviewed route for it.

Each local wrapper must work without Creative Studio and without sibling
plugins. Toolbox maintains discovery and installation information. Creative
Studio owns cross-plugin selection, sequencing and handoffs. Do not invoke
Studio, Open Assets or another companion as a prerequisite for using Toolbox.

## Built-in capability: Earshot

Earshot is part of this plugin, not a catalog entry to install separately.
Its instructions are [references/earshot/earshot.md](references/earshot/earshot.md);
read that file before any Earshot step. Discovery for other plugins is
`capabilities.json` in the plugin root.

- Route here: a request to measure, hear, choose, compare or sync-check
  audio, trim a sound-effect take, render cue sound effects from the Earshot bank, screen a
  sound-effect pack (boomy, hissy, too long), map a recording (speech, music,
  noise, hits, faults and their repair), compare it with a reference track, or gate a master's loudness before delivery, or a
  `framecore-task-request/1` with `provider.capability: "earshot"`.
- For a creative sound task look first for `framecore-passport.json` in the
  project's folder and up to four folders above it. Take `sound.direction`,
  `sound.leaves_free` (what the sound must leave free) and `sound.music` as
  decided and do not ask for them again. Append each sound file the project
  keeps to `assets` with `path` (relative to the passport), `role`, `source`
  and `licence`, raise `revision` by one and set `updated`; change nothing
  else, and never a field named in `locked`. The user's newest words win. No
  passport changes nothing; a plain measurement does not need one.
- One agent is the default. When another agent's written brief names you as a
  role of its team (usually the mixing engineer), do only that job: write only
  to the files it names, read the passport but do not change it (return the
  lines for `assets` instead), never start helpers yourself, and say what you
  could not check.
- First run `status --json` with the launcher named in the instructions.
  Setup, model downloads, model reuse from another root and adding source
  are plans until the user agrees; then add `--yes`. Return a needed setup as
  `needs_consent` with that plan, not as a failure. Every setup question
  names the size and how long the engine lasts on this host, from "Where
  installs go" (in ChatGPT, the Claude apps and a cloud session: only
  this conversation; on the user's computer: installed once).
- `status` lists other runtime roots under `candidates` and never picks one;
  the user chooses `--root`. For an `unlocked_legacy` root, offer a new locked
  root with `fetch-models --from <old root>`; use `--allow-unlocked` only with
  the user's agreement and label it in the result.
- For a request with a task id, run the operation through
  `capabilities/earshot/scripts/envelope.py` in the plugin root (syntax in
  the instructions, section 6) so the caller gets a validated
  `framecore-task-result/1` with hashes, readiness and what did not run.
  `envelope.py` refuses `exec`; run each reading as its own `run <command>`.
- There is no other route: no `earshot-audio` plugin, no `earshot-local`
  binary, no Studio `listen.py` bridge and no bare venv interpreter. If the
  launcher cannot run in this host, say so and give the commands; never
  report a reading that did not run.
- Toolbox does not call Creative Studio, Open Assets or any catalog entry.
  The caller keeps the brief, the master timeline and the final review.

## Catalog

### Creative

| Plugin | What it is for | How it helps Studio | Runs | Works in | Menu |
| ------ | -------------- | ------------------- | ---- | -------- | ---- |
| `earshot-audio` | Built into Toolbox: measures, selects and synthesizes audio, builds sound kits and assembles supplied recordings with cue and source evidence. | Gives Studio's films sound effects placed on the right frame and a loudness check before delivery. | session-install | Built into Toolbox. Installs its Python 3.12 engine (light about 470 MB) for the conversation after your yes; the full tier also downloads models (PyTorch, Hugging Face) and needs those hosts allowed. Claude Code (desktop, cloud, phone), Cowork, Codex and ChatGPT with public internet access on; fresh host activation NOT_RUN | Sound: loudness, sound effects and sync for your video |
| `logo-design` | Designs, critiques and delivers logos (brief, concepts, SVG construction, testing, brand guidelines) with a library of 1,400+ reference logos. | Gives Studio's brand and campaign work a real logo with construction and usage rules. | ready | Chat, Cowork and Claude Code (scripts need python3, which sessions have) | Design & web: logos with brand rules and SVG files |
| `hallmark` | Designs web pages and app UIs that do not look AI-generated, with themes, a slop linter and optional generated images (Together AI). | Builds the landing page or app screen that a Studio campaign points to, without the AI look. | ready | Chat: skill. Cowork and Claude Code: skill plus optional screenshot scripts (Node, Chromium) | Design & web: pages and app screens that do not look AI-made |
| `nateherk-design` | Builds premium scroll-driven websites (scrollytelling, motion, typography), optional kie.ai images. | Builds the scroll-driven website for a Studio campaign or brand story. | ready | Chat, Cowork and Claude Code | Design & web: premium scroll-driven websites |
| `sepia` | Removes AI patterns from fiction and professional prose without changing what it says. | Gives Studio's scripts and copy a second pass that removes AI-sounding prose. | ready | Chat, Cowork and Claude Code | Writing: removes the AI tone from text (overlaps with Studio's Humanizer) |
| `wondelai-ux-design` | UX and UI design skills. | Adds UX and UI design method when a Studio project includes an app or site screen. | ready | Chat, Cowork and Claude Code | Design & web: UX and UI method for app and site screens |
| `taste-skill` | Art direction for landing pages, product pages, dashboards and app screens, with openly licensed pictures and a real-browser check. | Gives Studio's web and screen work a researched art direction and a browser check. | ready | Chat: skill. Cowork and Claude Code: skill plus a browser check that installs for the conversation | Design & web: art direction for pages and screens (live checks need Node 22+ and a browser) |
| `pinterest-references` | Moodboards and style, typography and composition references from public Pinterest pins, searched by keyword through a pinned local MCP server; each saved image keeps its pin link and author. References only, not licensed assets. | Feeds Studio's reference packs and style research with real-world examples, kept apart from usable assets. | session-install | Claude Code on a computer with Google Chrome in its standard place, and Claude Code cloud (which has it); Node.js with npx fetches the pinned server; Cowork Unknown; Codex through its own `.codex-plugin` package; chat: skill only, no search | Design & web: Pinterest moodboards and style references (not assets) |
| `pdf-design` | Designs client-ready PDFs page by page (offers, reports, one-pagers, 16:9 decks) with six themes, Polish letters and a check of every page. | Turns a Studio brief, offer or campaign summary into a designed PDF for the client. | ready | Cowork and Claude Code: Node 22+ and Chrome, Chromium or Edge. Chat: skill; printing depends on the session | Design & web: plan offers and reports here (PDF printing needs Node 22+ and a browser) |
| `rife-interpolate` | Smooths footage (24 or 30 to 60 fps), makes slow motion and fills in low-frame-rate renders with RIFE frame interpolation on the graphics card. | Gives Studio's edits smooth slow motion and higher frame rates from the footage it already has. | session-install | Claude Code on a Mac (Apple Silicon or Intel) or Linux; downloads the pinned program (about 830 MB once, about 45 MB kept) after your yes; needs ffmpeg; in the cloud it first installs a software Vulkan driver (Mesa) after your yes and runs on the CPU, about 2 h for 23 s of full-HD 60 fps, so the Mac is much faster; Cowork Unknown; chat: skill only | Video & animation: smoother footage and slow motion |

### Dev tools

| Plugin | What it is for | How it helps Studio | Runs | Works in | Menu |
| ------ | -------------- | ------------------- | ---- | -------- | ---- |
| `antislop` | Six rule skills that keep UI, copy and code from looking AI-generated, plus a local colour-contrast checker. | Keeps the UI, copy and code around Studio's work from looking AI-generated. | ready | Chat: skills. Cowork and Claude Code: skills plus a local contrast checker (Python 3) | Writing: rules so UI, copy and code do not look AI-made |
| `web-quality-skills` | Web quality checks from Lighthouse and Core Web Vitals: speed, accessibility, best practices. | Checks the speed and accessibility of the pages a Studio campaign sends people to. | ready | Chat, Cowork and Claude Code; a Lighthouse audit installs for the conversation | Code: speed and accessibility check of a web page |
| `rea` | Reverse engineering of apps, sites and binaries you may analyse, each finding with its evidence, through a pinned local MCP server. | Shows how an existing app or site builds an effect, so Studio can plan a lawful reference. | session-install | Claude Code (desktop, cloud, phone) and Cowork install the tools for the conversation (Node 22.19+ for its MCP server, Chromium for web pages); native binaries also need Ghidra, IDA or Hopper, which are desktop apps; Codex through its own `.codex-plugin` package; chat: skill only | Code: shows how an app or site builds an effect |

### Marketing & growth

| Plugin | What it is for | How it helps Studio | Runs | Works in | Menu |
| ------ | -------------- | ------------------- | ---- | -------- | ---- |
| `marketing-skills` | 52 marketing skills: CRO, copywriting, SEO, email, analytics and launch. | Adds the marketing side of a Studio campaign: positioning, landing-page copy, ads, email and launch. | ready | Chat, Cowork and Claude Code | Marketing: 52 skills for copy, SEO, ads, email and launch |

## Notes on each entry

How to use an entry, what to watch out for and its review link are in
[references/entries.md](references/entries.md). Read only the section of the
entry the user asked about or picked; the plain list never needs it.
