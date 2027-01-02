# Changelog

All notable changes to UI engineer are listed here. Versions follow semantic versioning.

## v0.5.5

- Fixed: a saved answer from `.crew/` won over an option that you typed in its short form. Typing the start of an option now counts the same as typing it in full.

## v0.5.4

- `literal_colours.py` is fast on minified CSS. One line with 4,000 rules took more than two minutes and now takes under a second. What it finds and prints is the same as before.
- Two new tests stop with an error when a long line takes more than 15 seconds.

## v0.5.3

- `literal_colours.py` reads a value that runs over several lines. Before, every colour in a gradient or shadow written on its own line was missed without a word.
- A colour kept in a name such as `solid` or `photo` is found. Before, it was taken for an id.
- All 148 CSS colour names are found, not only 20. A font, an animation or a grid area with the name of a colour is left alone.
- Palette classes for one side such as `border-t-red-500` and `ring-offset-white` are found.
- `a:hover #fade {` and code commented out with `//` in SCSS or Less no longer count as colours.
- `contrast.py` treats `--icon-bg` and `--label-background` as surfaces. Before, they were checked as if they were text. It also reads all CSS colour names.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "UI Engineer: keep every screen true to your design system". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `scripts/literal_colours.py` lists every colour written straight into a screen, how often, where and which token it should
  be. `--max` holds today's count, so it can only go down.
- New: `scripts/contrast.py`, the crew's contrast check with inherited dark values, hsl and oklch. It prints a colour that
  passes and names what it could not read. Before, this agent promised computed contrast and shipped no script for it.
- New: a sample app and a worked example made by running both. Tests included, and CI runs them.
- `SKILL.md` is shorter and gives a first result before it asks.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `ui-engineer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
