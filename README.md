# SEO Backlinks

**When did a working redirect last disappoint a reader?** A publisher links to a guide with the right edition and a jump to the PDF. The download still exists and the server returns 200. The new page has lost the named section. The visitor lands at the top.

Use this Agent Skill to check referrals after a move, investigate reports of lost links and review placements for Google and Yandex. Start with a few examples or a local export. No paid account is required.

[Cases](examples/english.md) · [Instructions](SKILL.md) · [Profile and risk](references/backlink-profile.md) · [Browse all SEO skills for Google and Yandex](https://github.com/bogzak/seo-skills)

## Two links, one request

Open the [three report records](examples/report.csv) and [observed responses](examples/responses.json). A check of the publisher today confirmed record 1 in a paid slot with `rel="sponsored"` and record 3 in a comment with `rel="ugc nofollow"` under the same article. The publisher removed the beta announcement in record 2. A browser check confirmed that the PDF is available but the `#pdf` section is missing.

| Evidence | Decision |
|---|---|
| Three rows, two distinct source and target pairs | The two positions share a request. Count both placements. Keep the paid slot and user comment separate. |
| Two rows go through 301 to 200 | Restore the missing `#pdf` section in the new guide. Click both original links, verify the edition and download the file. |
| One old target returns 404 | The publisher removed the reference. Check whether the beta was retired before proposing a redirect. |

**Try it in chat.** Attach the single Markdown edition or use the installed skill. Supply the two files and the observations above.

> Which referrals still exist? Explain what a successful HTTP response misses. Give the developer one change, the publisher a check and a control case for the next release.

## Run locally

From the repository or extracted ZIP, try the [optional calculator](scripts/audit_backlinks.py) with Python 3.10 or later. It reads local files and uses the standard library.

```sh
python3 -IB scripts/audit_backlinks.py examples/report.csv --responses examples/responses.json
```

Look for `all.rows` = 3, `all.source_target_pairs` = 2 and `all.routes.by_request` with one 200 and one 404. `all.routes.by_row` counts two rows ending at 200. Confirming placement and testing the jump require the additional observations above. The single Markdown has a manual example and instructions. Run the calculator from a folder.

For your own data see [report columns and comparison](references/backlinks-cases.md). With a saved OpenLinx schema 1 crawl use the [two read-only queries](references/backlink-sql.md). A crawl of your own site can help verify known targets. For a profile you need evidence about referring pages.

## Install

Review the [skill instructions](SKILL.md). From your project directory, run the [skills CLI](https://github.com/vercel-labs/skills) for the agents you use.

```sh
npx skills add bogzak/seo-backlinks --project --agent codex --agent claude-code
npx skills list --project
```

Open a new session. Use `$seo-backlinks` in Codex or `/seo-backlinks` in Claude Code.

For a specific version, open the [releases](https://github.com/bogzak/seo-backlinks/releases), download `seo-backlinks.zip` and verify it against `SHA256SUMS`. Extract the ZIP into an empty folder. Place the entire `seo-backlinks` folder in `.agents/skills/` for Codex or `.claude/skills/` for Claude Code.

For a manual update, save your edits outside the skills directory. Move the previous skill folder out of that directory before installing the new one. Extracting over an old copy can leave retired files in place.

If you extracted the folder next to your project, you can also install it from there.

```sh
npx skills add ../seo-backlinks --project --agent codex --agent claude-code
```

Keep sources, private URLs, original exports and `--details` output local. A vendor label alone does not justify removal or disavowal. This audit gives recommendations. It sends no outreach and submits no list.

[Recovery checklist](references/backlinks.md) · [Change history](CHANGELOG.md) · [MIT license](LICENSE)
