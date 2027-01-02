# Changelog

All notable changes to Embeddable Tool Engineer Agent are listed here. Versions follow semantic versioning.

## v0.4.4

- Fixed: `embed_lint.py` missed a message to any origin when the star is the fallback, such as `origin || '*'`. It also missed one after a
  text with a bracket in it.
- Fixed: `font: 14px Arial` was not seen as a small font.
- Fixed: a page with `<meta name=viewport ...>` without quotes was reported as a page without a viewport tag.

## v0.4.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.4.2

- The page has a new title: "Embeddable Tool Engineer: build tools that work on other people's websites". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.4.1

Fixes to `embed_lint.py`. Some of these gave a false "0 problem(s)", so run it again on tools you passed before.

- Fixed: a path that does not exist, or a folder without front-end files, passed. That is now exit 2, and the number of files read is printed.
- Fixed: `postMessage(JSON.stringify(x), '*')`, a call over several lines and `targetOrigin: '*'` were not seen.
- Fixed: a listener counted as checked when the file used `location.origin` anywhere. Only the sender's origin counts now. `onmessage =` is checked too.
- Fixed: `apiKey`, `API_KEY` and keys that start with `sk-proj-` were not seen.
- Fixed: small fonts in rem, in decimals and in `fontSize` were not seen.
- Fixed: `.mjs`, `.cjs` and files with an ending in capitals were skipped.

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
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `embeddable-tool-engineer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
