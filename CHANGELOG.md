# Changelog

All notable changes to Website Migration Specialist Agent are listed here. Versions follow semantic versioning.

## v0.4.4

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.4.3

- The page has a new title: "Website Migration Specialist: find the broken links before you move your website". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.4.2

Fixes to `redirect_map.py`. **If your map holds full addresses, run it again with full addresses in `--new-urls`.**

- Fixed: a redirect to another domain counted as a hit when the new site has a page with the same path. It is now the issue `other host`. With or without `www.` counts as the same. If the list holds only paths, the script says that it could not check the host.
- Fixed: a map without rows, a list without URLs or a file that cannot be read is now exit code 2 with a line that says nothing was checked. An empty map was a pass.
- Fixed: it did not say which checks were left out when `--old-urls` or `--new-urls` is not given. It does now.
- Fixed: a map saved by Excel as CSV UTF-8 is read.

## v0.4.1

- `redirect_map.py` keeps query strings. `/item?id=1` and `/item?id=2` are two old pages, not a duplicate. Tracking parts such as `utm_source` are still dropped.
- An old `/?p=12` with no rule is now reported, because the new home page does not cover it. Many queries that fall under one path rule are reported too.
- `--host` says what the new host can match: Netlify, Vercel, Apache and Nginx can match a query with the right rule, a Cloudflare `_redirects` file cannot. For any other host it asks you to test one first.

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
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `website-migration-specialist-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
