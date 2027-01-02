<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Embeddable Tool Engineer Agent: Build a small tool that fits any partner's page and keeps your key on the server. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Embeddable Tool Engineer: build tools that work on other people's websites

AI builder for embeddable web tools: an AI agent skill for any AI assistant or agent.

<h3>Build a small tool that fits any partner's page and keeps your key on the server.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.4.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/embeddable-tool-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of embed_lint.py: it names a height bug, a message sent to every site, a key in the browser and a small input font, then a clean pass." width="100%"></picture></p>

</div>

**Embeddable Tool Engineer Agent** is a free, open-source AI agent skill. It builds small free web tools such as calculators, checkers and summarisers that embed on any site and capture verified leads. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>No more white gap below the embed</h3>

<img align="right" src="assets/row-1.svg" alt="No more white gap below the embed: a captured run" width="470">

The height comes from a content wrapper, so the frame fits on every screen.

<br clear="all">

<h3>Messages go to one host only</h3>

<img align="right" src="assets/row-2.svg" alt="Messages go to one host only: a captured run" width="470">

It names the exact host in every message and checks the sender of every reply.

<br clear="all">

<h3>A spend cap before the model is called</h3>

<img align="right" src="assets/row-3.svg" alt="A spend cap before the model is called: quoted from the worked example" width="470">

The server route limits visitors and checks a daily cap before it uses the key it holds.

<br clear="all">

**What it won't do:** a full site (use the [Website Frontend Engineer Agent](https://github.com/bhaweshtibrewal/website-frontend-engineer-agent)) or hardening an existing API (use the [Backend Hardening Engineer Agent](https://github.com/bhaweshtibrewal/backend-hardening-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

- Lays out the tool page: intro, three step cards and inputs beside a live preview. The result has copy and download buttons.
- Builds phones first: form under the headline, inputs at 16 px or larger, tested at 390 and 412 px.
- Sizes the frame from a content wrapper so it never leaves a growing white gap.
- Keeps popovers on screen by asking the host which slice of the frame is visible.
- Keeps every secret on a server: a validating database function for anonymous writes and a rate-limited model proxy.
- Ships `scripts/embed_lint.py` to catch wildcard origins, document-height sizing, tiny inputs and secrets in browser code.
- **Launch listing hand-off.** Each free tool goes to the launch owner ready to list in directories and registries.
- **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/embeddable-tool-engineer-agent.md`, detects what
  it can and asks at most 5 questions with defaults (never a secret, never over your edits).

**What the script does not see:** `embed_lint.py` knows only a few shapes of keys, so a clean run is not proof that no secret is in the code: use a secret scanner too.
It sees that a listener reads the sender's origin, not that the comparison is right.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/embeddable-tool-engineer-agent
cd embeddable-tool-engineer-agent/examples
python3 ../skills/embeddable-tool-engineer-agent/scripts/embed_lint.py bad/embed.js bad/tool.css
python3 ../skills/embeddable-tool-engineer-agent/scripts/embed_lint.py good/embed.js good/tool.css
python3 ../skills/embeddable-tool-engineer-agent/scripts/embed_lint.py bad/embed.js
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/embeddable-tool-engineer-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only embeddable-tool-engineer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/embeddable-tool-engineer-agent.md` (this role's answers). If they are missing it detects what it can from your
project, asks at most 5 short questions with a default for each and shows what it will save before saving it. Say
"skip" to use the defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a
secret (only the name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/embeddable-tool-engineer-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- Building a free calculator, checker or summariser that embeds on other sites.
- Fixing an embed that leaves a white gap or opens dropdowns off screen.
- Adding a model-powered feature to a public tool without exposing the key.
- Capturing and confirming leads from a free tool.
- Preparing an embed for a partner's page.

## Example prompts

```text
Build a free savings calculator we can embed on our site and on two partner sites. Inputs on the left, live result on
the right, a short lead form after the result. No keys in the browser. Then lint it.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Embeddable Tool Engineer Agent is one folder in the open Agent Skills format (`skills/embeddable-tool-engineer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/embeddable-tool-engineer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install embeddable-tool-engineer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/embeddable-tool-engineer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only embeddable-tool-engineer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/embeddable-tool-engineer-agent
mkdir -p ~/.agents/skills && cp -R embeddable-tool-engineer-agent/skills/embeddable-tool-engineer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Embeddable Tool Engineer Agent?

Embeddable Tool Engineer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It builds small free web tools such as calculators, checkers and summarisers that embed on any site and capture verified leads.

### Does Embeddable Tool Engineer Agent work with my AI assistant?

Yes. Embeddable Tool Engineer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Embeddable Tool Engineer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Embeddable Tool Engineer Agent installed?

Run `npx skills add bhaweshtibrewal/embeddable-tool-engineer-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Embeddable Tool Engineer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install embeddable-tool-engineer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/embeddable-tool-engineer-agent
/plugin install embeddable-tool-engineer-agent@embeddable-tool-engineer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/embeddable-tool-engineer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/embeddable-tool-engineer-agent
cp -R embeddable-tool-engineer-agent/skills/embeddable-tool-engineer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/embeddable-tool-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/embeddable-tool-engineer-agent/SKILL.md  the workflow (Agent Skills format)
AGENTS.md                         the same workflow for other agents
skills/embeddable-tool-engineer-agent/references/   page anatomy, frame protocol, safe backend
skills/embeddable-tool-engineer-agent/scripts/embed_lint.py   front-end embed lint
tests/                            plain-assert tests (python3 tests/run_all.py)
skills/embeddable-tool-engineer-agent/references/   page anatomy, frame protocol, safe backend
skills/embeddable-tool-engineer-agent/scripts/embed_lint.py   front-end embed lint
tests/                            plain-assert tests (python3 tests/run_all.py)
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
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/embeddable-tool-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/embeddable-tool-engineer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Embeddable%20Tool%20Engineer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/embeddable-tool-engineer-agent/edit/main/skills/embeddable-tool-engineer-agent/SKILL.md), change it and press the green button. GitHub makes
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

Embeddable Tool Engineer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
