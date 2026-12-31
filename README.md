<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="UI Engineer Agent: Find every colour written straight into your screens and the token it should be. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# UI Engineer: keep every screen true to your design system

AI design system engineer: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Find every colour written straight into your screens and the token it should be.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.1" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/ui-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of literal_colours.py on an invented booking app: nine colours sit outside the tokens, each with its file, line and the token to use." width="100%"></picture></p>

</div>

**UI Engineer Agent** is a free, open-source AI agent skill. It owns the design system layer of a web product: design tokens, token-only primitives, the app shell, icons, the theme switch and the automated guards that keep literal colours out of screens. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The grey that fails in the dark</h3>

<img align="right" src="assets/row-1.svg" alt="The grey that fails in the dark: a captured run" width="470">

A second script checks every text colour on every surface and prints one that passes.

<br clear="all">

<h3>Each colour gets a decision</h3>

<img align="right" src="assets/row-2.svg" alt="Each colour gets a decision: quoted from the worked example" width="470">

A near match is not swapped blindly. You see what the colour does first.

<br clear="all">

<h3>Every state, not only the default</h3>

<img align="right" src="assets/row-3.svg" alt="Every state, not only the default: quoted from the worked example" width="470">

Hover, focus, active, disabled and error are checked in both themes. The aria roles stay unchanged.

<br clear="all">

<h3>Long labels do not clip</h3>

<img align="right" src="assets/row-4.svg" alt="Long labels do not clip: quoted from the worked example" width="470">

The longest real label is tried at a phone width, and the toolbar is allowed to wrap before it ships.

<br clear="all">

**What it won't do:** building the pages made from the system (use the [Website Frontend Engineer Agent](https://github.com/bhaweshtibrewal/website-frontend-engineer-agent)) or the brand rules themselves (use the [Brand Lead Agent](https://github.com/bhaweshtibrewal/brand-lead-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. **Colours outside the tokens.** `literal_colours.py` lists each one, how often, where and the token to use.
2. **A limit that only goes down.** `--max` keeps new ones out while you clean the old ones.
3. **Contrast by computation.** `contrast.py` checks every text on every surface in both themes and prints a colour that passes.
4. **Tokens.** One name per job and one value per theme, with a checklist.
5. **Components.** Every state in both themes, role, keys and focus per component.
6. **Theme switch.** Light and dark without a flash, under a strict security policy too.
7. **Touch and long labels.** The longest real label in the narrowest place at 390 px.
8. **Guards you can trust.** Planted offenders that must fire and real patterns that must pass.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/ui-engineer-agent
cd ui-engineer-agent/skills/ui-engineer-agent/scripts/sample-app
python3 ../literal_colours.py . --tokens tokens.css
python3 ../contrast.py tokens.css --suggest | tail -3
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/ui-engineer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add ui-engineer -- npx -y bhaweshtibrewal-crew --only ui-engineer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

It runs both scripts on your project and shows the result before any question. Then it reads `.crew/profile.md` (shared by
every crew member) and `.crew/ui-engineer-agent.md` if they exist, asks at most 3 short questions with defaults and offers to
save the answers. Say "skip" to use the defaults or "reconfigure" later. It never stores a secret (only the name of an
environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/ui-engineer-agent/SKILL.md`, two scripts with a sample app and reference files that load only
   when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It gives a first result, then asks only for what is missing.
4. The scripts are Python (standard library, no network) and change nothing. No binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Fix the token, never the screen. If a screen looks wrong in one theme, the token or the component is wrong.
- A proposal is not a swap. Look at what the colour does (text, surface, line, warning) before you use the token beside it.
- One name per job, one value per theme. The name says the job (`--text-muted`), not the colour.
- A guard is never loosened so a change can get through.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Add a token for the success background in both themes."
- "The disabled state of Button is unreadable in dark mode. Fix it."
- "Add a light and dark theme switch to the app."
- "Add three new icons to the icon set."
- "Extend the style guard to catch inline box shadows."

## Example prompts

```text
Add a --surface-success token in light and dark. Compute contrast for the text tokens that sit on it and update the
design doc.
```

```text
Check every state of Button, Input and Select in both themes and fix any that fail contrast. Do not touch screens.
```

```text
Extend our no-literal-colours guard to catch inline box-shadow, and prove it with planted offenders.
Make our Dialog and Menu primitives keyboard accessible and add a specimen page for each.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`literal_colours.py` and `contrast.py` do not see colours built while the page runs, colours in pictures and which text really sits on
which surface. `--max 40` holds today's count of colours, so it can only go down.

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

UI Engineer Agent is one folder in the open Agent Skills format (`skills/ui-engineer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install ui-engineer-agent@bhaweshtibrewal` or copy `skills/ui-engineer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/ui-engineer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/ui-engineer-agent
mkdir -p ~/.agents/skills && cp -R ui-engineer-agent/skills/ui-engineer-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is UI Engineer Agent?

UI Engineer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It owns the design system layer of a web product: design tokens, token-only primitives, the app shell, icons, the theme switch and the automated guards that keep literal colours out of screens.

### Is UI Engineer Agent a Claude skill?

Yes. UI Engineer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does UI Engineer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does UI Engineer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/ui-engineer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can UI Engineer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is UI Engineer Agent installed?

Run `npx skills add bhaweshtibrewal/ui-engineer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is UI Engineer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install ui-engineer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/ui-engineer-agent
/plugin install ui-engineer-agent@ui-engineer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/ui-engineer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/ui-engineer-agent
cp -R ui-engineer-agent/skills/ui-engineer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/ui-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/ui-engineer-agent/SKILL.md          the workflow (Agent Skills format)
skills/ui-engineer-agent/references/       playbooks, templates and checklists
skills/ui-engineer-agent/references/house-look-defaults.md   reference
skills/ui-engineer-agent/scripts/   the two scripts and a sample app
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/ui-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/ui-engineer-agent/issues/new?template=agent-got-it-wrong.yml&agent=UI%20Engineer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/ui-engineer-agent/edit/main/skills/ui-engineer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

UI Engineer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
