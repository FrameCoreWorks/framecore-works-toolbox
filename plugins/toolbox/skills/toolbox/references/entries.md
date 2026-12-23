# Notes on each catalog entry

One section per entry of the catalog in [the skill](../SKILL.md). Read only the one you need.

## earshot-audio

- Use: built into Toolbox; nothing else to install as a plugin. Ask Toolbox to measure
  audio, choose a sound, render cue effects or review sync (in Claude, `/toolbox:toolbox`
  with the task). The separate `earshot-audio` plugin of Toolbox 1.0.x is retired.
- Watch out: installing Toolbox does not install the engine or models. Check runtime
  status and approve a setup plan when needed; an existing runtime is listed, never
  picked for you. It works without Studio or other catalog entries. Full-tier
  inference and fresh host activation remain NOT_RUN.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/earshot-audio.md

## logo-design

- Use: ask for a logo or a logo critique, or `/logo-design:logo-design`.
- Watch out: the reference library holds real trademarks; do not ship them.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/logo-design.md

## antislop

- Use: loads by description on UI, copy and code work; `/antislop:antislop` for the full rule set.
- Watch out: its skills may load on many tasks; disable it in projects where you do not want its rules.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/antislop.md

## hallmark

- Use: describe the page or redesign, or `/hallmark:hallmark`.
- Watch out: generated images go to Together AI only with `TOGETHER_API_KEY`; do not run `install-hook.mjs` unless you want a lint hook.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/hallmark.md

## nateherk-design

- Use: ask for a scroll-driven landing page, or `/nateherk-design:scroll-craft`.
- Watch out: images go to kie.ai only with `KIE_AI_API_KEY`.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/nateherk-design.md

## sepia

- Use: ask to de-AI a text, or `/sepia:sepia`.
- Watch out: overlaps with Studio's Humanizer.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/sepia.md

## web-quality-skills

- Use: ask to audit or speed up a page, or `/web-quality-skills:web-quality-audit`.
- Watch out: no special setup.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/web-quality-skills.md

## marketing-skills

- Use: ask a marketing task (landing page copy, CRO audit, email sequence).
- Watch out: integrations reach external services only with their API keys.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/marketing-skills.md

## wondelai-ux-design

- Use: ask a task in this area or call `/wondelai-ux-design:` and pick a skill.
- Watch out: none.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/wondelai-ux-design.md

## taste-skill

- Use: Ask for a landing page, a product page or an app screen with a strong art direction.
- Watch out: Found pictures keep their own licences; check each before client use. Its finish gate runs as a Stop hook while the skill is loaded (local, writes `.taste-skill/` in the project).
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/taste-skill.md

## pinterest-references

- Use: Ask for a moodboard, style research or a reference pack; the skill searches Pinterest and saves picked pins into `references/pinterest/` with a `.reference.json` (pin link, author, query, date).
- Watch out: References only: Pinterest images belong to their authors and never go into finished work (use Open Assets for usable media). Needs Google Chrome in its standard place; the server sets an ordinary Chrome user agent to read pinterest.com without signing in (owner exception recorded in the review). Pinterest's terms restrict automated collection: say so when offering it, install it only on an explicit opt-in, and keep searches small and occasional.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/pinterest-references.md

## pdf-design

- Use: ask for an offer, report, one-pager or deck as PDF, or `/pdf-design:pdf-design`.
- Watch out: it may download a Google font on its own, and it can read a brand site you name; both requests look like Chrome (owner-approved exception). To avoid that, ask for the bundled fonts only. Printing again replaces its `<name>-review` folder.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/pdf-design.md

## rife-interpolate

- Use: ask to smooth a clip, raise its frame rate or make slow motion; the skill shows the download plan, installs after your yes and checks the frames.
- Watch out: interpolation invents frames, so fast motion, text and edges need a look; one shot per run. Motion rendered from code is better rendered again at the target frame rate.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/rife-interpolate.md

## rea

- Use: Ask how a feature of an app, a bundle or a binary works; the skill calls the `rea` MCP tools.
- Watch out: Lawful targets only; native binaries need Ghidra, IDA or Hopper.
- Review: https://github.com/FrameCoreWorks/framecore-works-toolbox/blob/main/reviews/rea.md
