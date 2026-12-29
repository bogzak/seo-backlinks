# Work from the input you have

## Choose the next check

- **Only a domain.** Establish the site boundary and priority pages. Ask for one dated report or a few referring page URLs with targets and placement context. For a first check, inspect one important referral and one reported loss. State what could be decided from each. Skip profile totals until data exists.
- **Before a move.** Add historical destinations from reports, server logs and campaign records to the URL map. Include legacy hosts, assets, language versions, fragments and parameter variants. Record the owner, equivalent content or explicit removal and the action to test. Sample valuable referrals, mistakes and a path that should remain untouched. Recheck real clicks and old request URLs after release.
- **Two reports.** Align property, subdomains, source, dates, filters, live/lost scope, grouping, limit and units before comparing. If they differ, reproduce a common view or report the intersection of identifiable pairs only. Preserve conflicting evidence. A row absent in the next sample is a lead. Check a current source and any replacement. Discovery time can differ from publication time.

## Interpret common exports

| Report | Useful evidence | Limit |
|---|---|---|
| [Google Search Console Links](https://support.google.com/webmasters/answer/9049606?hl=en) | Sample with grouping by canonical target and root domain. Look for an actual link URL that differs from the target. | Older links may remain. Normalized pairs may merge. Text counts ignore case and can include blanks. `nofollow` is unknown. Never align separate site, target and anchor lists by row number. |
| [Yandex Webmaster broken external links](https://yandex.ru/support/webmaster/ru/site-indexing/external-links) | A sample of inbound routes with 4xx/5xx errors and discovery context. | A problem report cannot supply the entire profile denominator. Rechecks, intermediate hops and grouping may affect visibility. |
| [Ahrefs grouped backlinks](https://help.ahrefs.com/en/articles/1325438-how-the-group-similar-links-filter-in-the-backlinks-report-works) and [loss reasons](https://help.ahrefs.com/en/articles/920461-understanding-link-lost-reasons) | Keep the group size, lost status, drop reason and loss date separately. Distinguish the referring page status from each target response. | Group sizes do not reconstruct individual placements. A retired redirect can coincide with a working direct replacement. Blank loss fields cannot confirm a live link. |

Label the date in `Lost` as a **provider observation**. For example, `Drop reason=tooold` with a date supplies no date of removal by an editor. Source HTTP codes also belong to a particular check. Keep old evidence dated even when a target is tested again.

## A small audit by hand

A publisher placed “Guide v2” in a paid slot with `rel="sponsored"`. Its target below permanently moved to `/guide?v=2`. A second publisher removed an old announcement. A third report row refers to the same download in the first publisher's comments, with `rel="ugc nofollow"`. Both remaining links were checked today. The new page offers the right file but the `#pdf` section is missing.

```csv
source_url,target_url,anchor,lost_status,drop_reason,lost,links_in_group
https://press.example/p,https://docs.example/old?v=2#pdf,Guide v2,,,,1
https://news.example/a,https://docs.example/beta,Beta,removedfromhtml,,2026-06-05,1
https://press.example/p,https://docs.example/old?v=2#pdf,Download PDF,,,,1
```

```json
[
  {"url":"https://docs.example/old?v=2","status_code":301,"next_url":"https://docs.example/guide?v=2"},
  {"url":"https://docs.example/guide?v=2","status_code":200},
  {"url":"https://docs.example/beta","status_code":404}
]
```

Three records give two source → target pairs. Two verified positions on one publisher share a request and both end at 200. Neither the placement count nor the fragment check comes from the response table. Report the missing jump separately from availability of the file. Restore the section, then follow both original links to it and confirm the edition and download. Preserve the two different qualifications. The stale beta row has no current placement. Verify the removal decision before changing its 404.

## Optional local calculation

With a ZIP or installed skill and Python 3.10+, run from the skill folder. No network or third-party packages are used. Save the blocks above as `report.csv` and `responses.json`, or supply your own files.

```sh
python3 -IB scripts/audit_backlinks.py report.csv --responses responses.json
```

- Supply one UTF-8 comma- or tab-delimited report with headers and absolute HTTP(S) URLs. Use `source_url,target_url` or `Referring page URL,Target URL`. Select inbound rows using the agreed site boundary beforehand. The calculator cannot infer ownership or convert aggregate reports into pairs.
- Optional headers are `anchor`, `links_in_group`, `source_http` (`Referring page HTTP code`), `is_spam`, `nofollow`, `sponsored`, `ugc`, `first_seen`, `last_seen`, `lost_status`, `drop_reason` and `lost`. Spaces in headers become underscores and case is ignored. Additional columns stay in the original only. Use ISO dates or timestamps, positive group sizes and true/false flags. Blanks are allowed for optional fields. Source HTTP 0 means unknown.
- Use `--responses` with one or several disjoint files from the same observation phase. The option can repeat. Include one row per exact request without a fragment. Include integer `status_code` or null and the resolved absolute `next_url` for a recorded redirect. For null, preserve `blocked_by_robots_txt`, `skip_reason` or `fetch_error` when known. A complete JSON result of the [first OpenLinx query](backlink-sql.md) also works. A raw `Location` alone is insufficient. Run each dated snapshot separately. Keep `scripts/http_routes.py` next to the calculator.
- If both `redirect_location` and `next_url` are present, compare the [resolved reference](https://www.rfc-editor.org/rfc/rfc3986.html#section-5.2) with the exact next request. Preserve repeated keys, order, empty `?` and double slashes. A recorded request may omit the header fragment. Two different explicit fragments, a changed query or inconsistent fetch states require review before counting. Check crawler normalization and obtain the missing observation. Never rewrite a source row to force a match.
- Retain `fetch_state`. When the code is null, `error`, `queued` and `skipped` keep the failure or pending state. A robot block can explain a skip. With an override, a policy flag and an actual response can coexist. A recorded loop followed by an unobserved request stays a loop. A loop flag followed by a terminal response requires reconciliation.
- Output reports rows, exact URL pairs, hostnames, original targets, optional field counts and top ten exact anchor texts by rows and distinct hosts. A text is identified by its first data record starting at 1. Ties follow input order. Blanks are retained. The host excludes port and uses lowercase. Group-size sums are diagnostic. `no_loss_fields` is shown only when all three loss headers exist. It counts rows with all three blank.
- Routes show first responses by row, then terminal codes or gaps by HTTP request and by original row. Only the fragment is removed for matching. A missing first record is `absent`. An incomplete redirect is `missing_hop`. An observed code is a technical result only. With the example expect two request keys ending at 200 and 404 respectively, and two rows ending at 200. `--details` includes sensitive request URLs, record numbers and verbatim top anchor texts. Use locally only.
- Use consistent spelling for hostnames. The script does not merge IDNs with their Punycode equivalents or infer common ownership. Percent escapes in hostnames are rejected. Keep escapes in paths and queries intact.
- On a format error, fix a working copy and document the mapping. Retain the original and rejected rows. Do not mix dates, duplicate JSON keys or supply contradictory fetch states. For an unsupported source, count manually by the same units. Continue with [recovery](backlinks.md) or [placement and risk decisions](backlink-profile.md).
