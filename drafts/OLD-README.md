# ui-design-craft

A small agent skill for building or revising UI: layout and chrome, type, motion, design engineering, and a checkable list of AI-slop tells.

The rules come from design posts bookmarked on [Shashank](https://x.com/shashankmay6)'s X account, plus the articles, labs, and skills those posts link to. Every rule in `SKILL.md` cites a source post. The full set of design bookmarks used is in [`sources.md`](sources.md).

This is not a theme pack and it does not replace a product's existing design system.

## Install as an agent skill

The skill file is [`SKILL.md`](SKILL.md). The slug is `ui-design-craft`.

**Cursor, Claude Code, Codex, or any agent that loads Agent Skills:**

- Copy this folder (or just `SKILL.md`) into the project's or the user's skills directory as `ui-design-craft/SKILL.md`.
- Or, once you have this repo locally:

  ```bash
  npx skills add <this-repo-url> --skill ui-design-craft
  ```

  (Exact `skills` CLI flags can vary; the important part is that the agent can see the `SKILL.md` frontmatter.)

**Grok Bot / Cursor user skills:** ask the bot to save `SKILL.md` as a user skill named `ui-design-craft`. Do not paste the file into a chat and call it installed.

After it is installed, the skill should load when you are building or revising an interface, a landing page, visual motion, or app chrome.

## What's in this repo

| File | What it is |
| --- | --- |
| `SKILL.md` | The skill: frontmatter plus checkable rules |
| `sources.md` | Every design bookmark used (handle, date in IST, URL, one-line takeaway) |
| `README.md` | This file |

## Scope of the sources

Bookmarks were re-pulled on 6 Dec 2026, Asia/Calcutta (IST). 74 bookmarks in total, 18 of them design-related, 9 of those new since 21 Nov 2026. Likes were not used for this skill.
