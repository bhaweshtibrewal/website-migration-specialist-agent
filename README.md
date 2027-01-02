<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Website Migration Specialist Agent: The migration specialist that finds the broken redirect before you switch DNS. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Website Migration Specialist: find the broken links before you move your website

AI agent skill for any AI assistant or agent.

<h3>The migration specialist that finds the broken redirect before you switch DNS.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.4.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/website-migration-specialist-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of redirect_map.py: a missing redirect, a chain, a dead target and a home page redirect, then none after the fixes." width="100%"></picture></p>

</div>

**Website Migration Specialist Agent** is a free, open-source AI agent skill. It moves a site to a new platform or host without losing pages, redirects or rankings. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Loops found before visitors do</h3>

<img align="right" src="assets/row-1.svg" alt="Loops found before visitors do: a captured run" width="470">

Two old pages that point at each other never load. It names both.

<br clear="all">

<h3>Every page compared, old and new</h3>

<img align="right" src="assets/row-2.svg" alt="Every page compared, old and new: quoted from the worked example" width="470">

Differences are fixed or accepted by you before DNS changes.

<br clear="all">

<h3>Email keeps arriving</h3>

<img align="right" src="assets/row-3.svg" alt="Email keeps arriving: quoted from the worked example" width="470">

Mail records are copied and checked on both sides before the site moves.

<br clear="all">

<h3>It tries the platform first</h3>

<img align="right" src="assets/row-4.svg" alt="It tries the platform first: quoted from the worked example" width="470">

Each thing the move needs is tested on a scratch page before you get an estimate.

<br clear="all">

**What it won't do:** designing the new pages (use the [Website Strategist Agent](https://github.com/bhaweshtibrewal/website-strategist-agent)) or fixing search rankings later (use the [SEO Specialist Agent](https://github.com/bhaweshtibrewal/seo-specialist-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. Collects the old page list, top pages and the new design.
2. Tests the target platform live (create, insert, styles, forms, redirects, robots, publish, backups) before estimating.
3. Plans native pages with one URL each. Takes a backup before every writing session.
4. Checks the redirect map (`scripts/redirect_map.py`) for uncovered URLs, chains, loops, missing targets and home page dumping.
   Query strings count (`/item?id=1` and `/item?id=2` are two pages) and `--host` says if the new host can match them.
5. Runs page-by-page QA and a switch-over checklist.
6. For a host move: locks main, compares values by hash, proves parity page by page (status, headers, screenshots),
   checks the new host's defaults, moves DNS with email records first and gets a security review after.
7. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/website-migration-specialist-agent.md`, detects
   what it can and asks at most 5 questions with defaults (never a secret, never over your edits).

The script uses only the Python standard library. It checks files and never changes a live site. Run the tests with `python3 tests/run_all.py`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/website-migration-specialist-agent
cd website-migration-specialist-agent/examples
python3 ../skills/website-migration-specialist-agent/scripts/redirect_map.py before/map.csv --old-urls old.txt --new-urls new.txt
python3 ../skills/website-migration-specialist-agent/scripts/redirect_map.py after/map.csv --old-urls old.txt --new-urls new.txt
python3 ../skills/website-migration-specialist-agent/scripts/redirect_map.py loop.csv
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/website-migration-specialist-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only website-migration-specialist-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/website-migration-specialist-agent.md` (this role's answers). If they are missing it detects what it can from
your project, asks at most 5 short questions with a default for each and shows what it will save before saving it. Say
"skip" to use the defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a
secret (only the name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/website-migration-specialist-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes.
- Test the target platform's API, tools and plan limits live before you give any estimate. Docs and sales pages are not proof.
- Back up the site before any agency, person or AI session writes to it.
- Every old URL that had traffic or links gets a redirect to its closest new page. Never send them all to the home page.
- The approved design or prototype is the spec. QA flags defects against it, not the author's deliberate choices.
- Plan upgrades, prices and DNS changes are the owner's call.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "We are moving our site to a new builder. Plan it so we keep our rankings."
- "How long will it take to move these 40 pages?"
- "Check our redirect map before we switch DNS."
- "QA every page of the new site against the old one."
- "Can the new platform's API do this, or do we need a higher plan?"
- "We are moving the same site to a new host. Prove nothing changed and switch DNS without breaking email."

## Example prompts

```text
We are moving 40 pages from our old site builder to a new one. Test what the new platform's API can do and give me a real estimate.

Here is our redirect map and the old sitemap. Check it before we switch DNS on Friday.

We are moving our site to a new host. Run the parity check on every page and plan the DNS switch with email first.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Website Migration Specialist Agent is one folder in the open Agent Skills format (`skills/website-migration-specialist-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/website-migration-specialist-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install website-migration-specialist-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/website-migration-specialist-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only website-migration-specialist-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/website-migration-specialist-agent
mkdir -p ~/.agents/skills && cp -R website-migration-specialist-agent/skills/website-migration-specialist-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Website Migration Specialist Agent?

Website Migration Specialist Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It moves a site to a new platform or host without losing pages, redirects or rankings.

### Does Website Migration Specialist Agent work with my AI assistant?

Yes. Website Migration Specialist Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Website Migration Specialist Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Website Migration Specialist Agent installed?

Run `npx skills add bhaweshtibrewal/website-migration-specialist-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Website Migration Specialist Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install website-migration-specialist-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/website-migration-specialist-agent
/plugin install website-migration-specialist-agent@website-migration-specialist-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/website-migration-specialist-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/website-migration-specialist-agent
cp -R website-migration-specialist-agent/skills/website-migration-specialist-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/website-migration-specialist-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/website-migration-specialist-agent/SKILL.mdthe workflow (Agent Skills format)
skills/website-migration-specialist-agent/scripts/redirect_map.py
skills/website-migration-specialist-agent/references/platform probe, QA doc, cutover checklist
tests/                            offline tests: python3 tests/run_all.py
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
pip install skills-ref && agentskills validate skills/website-migration-specialist-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/website-migration-specialist-agent/issues/new?template=agent-got-it-wrong.yml&agent=Website%20Migration%20Specialist%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/website-migration-specialist-agent/edit/main/skills/website-migration-specialist-agent/SKILL.md), change it and press the green button. GitHub makes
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

Website Migration Specialist Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
