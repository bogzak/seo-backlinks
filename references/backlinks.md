# Restore an inbound journey

Use a row for each observation, a separate record for each verified placement and a route for each distinct request in a comparable check. Keep these connected by IDs. One fetch may serve many rows and different visitor needs.

## Establish scope

- Record the audited sites and hosts, report, grouping, filters, observation dates, crawl limits, client, location and relevant user state. Internal navigation, links leaving our site and links coming in require different evidence. Check ownership before calling two hosts independent publishers.
- With only a crawl of our site, describe known target responses. With a target list, start from that list, keep every unmatched address and report coverage. If placements or donors cannot be counted, say **unknown**. Ask for dated source → target pairs and a current placement check. Do not use outgoing links as a substitute.
- Preserve the reported target, actual raw `href`, resolved URL, each request and response, final URL and any declared or engine-selected canonical in separate fields. A grouped target or canonical alone cannot establish the URL a reader follows.

## Check the publisher and the route independently

1. Check the original source, its new location if moved, rendered link when needed, surrounding promise, visible text or image `alt`, position, date and all `rel` values. Check the actual [link element](https://developers.google.com/search/docs/crawling-indexing/links-crawlable). A source HTTP error concerns the publisher. A source 200 alone proves no placement. Distinguish *present*, *confirmed removed/replaced*, *unavailable to this check* and *unverified*. Search for a replacement direct link before counting a loss.
2. Match any replacement by position, context and relationship to the publisher. A working comment link cannot establish that an editorial placement survived. Deduplicate observations of the same occurrence only with evidence. Count one placement per verified occurrence. Keep URLs, hosts, groups and known independent publishers separate. Do not add overlapping reports. A loss date in a provider report is an observation. Bound an actual removal between comparable dated presence and absence checks when possible.
3. Resolve the actual link against the document base. Keep scheme, path, slash, query order and repeated keys. Preserve the fragment for the browser test. Omit only the fragment from the HTTP request key. Record each response and `Location`. Check a third-party tracker from the first click and the first controlled address separately. Keep attribution parameters where required. Do not replay confidential or state-changing URLs.
4. Match the destination to the promise and the owner's intended replacement. Check language, edition, section, file, product and action as relevant. Limit proposed redirect rules and publisher requests to the confirmed mappings. Name working variants to exclude, especially when an edition or language has its own URL. A title, canonical or HTTP 200 alone does not establish delivery. A private page may work correctly for its audience with `noindex`. A robot block establishes only that client's access. Treat missing, skipped, failed or incomplete observations as gaps unless another check resolves them.

If reported referrals fell, check attribution separately. Compare the same periods, pages and traffic segments. Trace consented test clicks, campaign parameters, any available referrer, server requests and recorded events. A change to tracking, classification or consent can alter the counts while delivery still works. A missing referrer alone cannot establish that the visitor never arrived.

## Choose one action per cause

**Check the move before shortening a route.** [Google](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) prefers a direct redirect. When the **domain and directory names change together**, [Yandex](https://yandex.ru/support/webmaster/ru/yandex-indexing/moving-site) specifies two hops, e.g. `old.example/a/ → new.example/a/ → new.example/b/`. Verify both steps and the equivalent result. Preserve that intentional route pending a migration decision. For a future move, consider changing one thing at a time. A publisher can still update its own link to the final equivalent.

| Evidence | Decision and retest |
|---|---|
| Moved permanently, equivalent destination verified | Use a permanent server redirect on managed addresses, normally direct, subject to the move exception above. Check the original click, final content and action, parameters and a nearby URL that must remain unchanged. |
| Correct result through a chain or temporary redirect | Record delivery as working. Shorten only unnecessary controlled steps after checking migration requirements. Change a temporary rule only after confirming permanence. Test both the destination and historic URL. |
| Irrelevant home, loop, missing resource or empty success page | Show the precise failure. Investigate a possible soft 404 separately. Restore the resource or route to a verified equivalent. Correct a donor typo or broken tracker at its source. Verify the first click through the final action. |
| Removed permanently without a substitute | Keep a truthful removal response. Propose retiring the outdated reference at the source. The visitor path may fail even when the status is correct. Preserve unrelated removals. |
| Old reference gone, target works | Check the article's new location and direct replacement. Record removal or replacement on the publisher side. A redirect on our site cannot restore the placement. |
| 401/403, 429, 5xx, fetch failure, denied robot or missing URL | Distinguish access policy, throttling, server failure and missing coverage. Retest the affected client appropriately. Do not bypass controls or assume permanent removal. |

[Google on moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) and [Yandex on redirects](https://yandex.ru/support/webmaster/ru/robot-workings/managing-redirects) support permanent 301/308 for permanent moves. For irretrievable content [Google describes 404/410 and soft 404s](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors). [Yandex on restructuring](https://yandex.ru/support/webmaster/ru/recommendations/changing-site-structure) allows a relevant section with similar offers in specific cases. Check the actual visitor need before proposing a section. A listing rarely replaces a promised file. Attribute an engine classification only to its report.

## Return a usable queue

Start with the date, row and pair counts, verified placements, distinct live target URLs and source units supported by the evidence. Partition **confirmed placements only** into promised result delivered, failed and unknown. Report any duplicates, removals and unverified sources outside that partition. If only targets are available, give request counts instead.

Prioritize consequential broken paths with evidence such as real referral traffic or an interrupted action. Separate working routes to simplify from urgent repairs and missing observations. For each cause include an example, affected URLs and placements, owner, change or decision still needed, acceptance test and control. Keep publisher requests as drafts. Repeat under comparable conditions, preserving unresolved cases. A working redirect cannot establish restored rankings, link credit or an updated search report.
