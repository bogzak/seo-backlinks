# OpenLinx and inbound target coverage

For an existing OpenLinx 0.1.0rc1, schema 1 crawl, pin the crawl and check [scope and completeness](openlinx.md) first. Use `linx sql --crawl <id-or-path> --file <query.sql>` for each query, or a read-only SQLite connection. Check `truncated` and any row limits. If incomplete, retrieve the full result locally before deriving totals. Adapt to available columns in other exports. For interpretation read [recovery](backlinks.md).

## Responses and the next recorded hop

```sql
SELECT u.url, u.fetch_state, u.skip_reason, u.blocked_by_robots_txt, u.fetch_error,
       u.status_code, u.redirect_location, dst.url AS next_url, u.in_redirect_loop,
       u.parsed, u.parse_error, p.title_1, p.meta_robots_noindex, p.x_robots_tag_noindex
FROM urls AS u
LEFT JOIN urls AS dst ON dst.id = u.redirect_url_id
LEFT JOIN pages AS p ON p.url_id = u.id
WHERE u.is_internal = 1
ORDER BY u.url
```

Join **from the external inventory** to the first URL actually requested. Keep unmatched targets. Distinguish scheme, slash, query and repeated keys. Remove a fragment for the request only. Record both raw `redirect_location` and resolved `next_url`. If both `redirect_location` and `next_url` are present, compare the [resolved reference](https://www.rfc-editor.org/rfc/rfc3986.html#section-5.2) with the exact next request. Preserve repeated keys, order, empty `?` and double slashes. A recorded request may omit the header fragment. Two different explicit fragments, a changed query or inconsistent fetch states require review before counting. Check crawler normalization and obtain the missing observation. Never rewrite a source row to force a match. Follow recorded hops until a terminal status, an already visited URL or a gap. A missing destination row, external hop or incomplete scope can end the observed chain early. A title alone cannot verify the promised action. If only a grouped report target is known, label coverage of that target separately.

rc1 starts a crawl from one seed. Check host rules, parameter stripping, robot policy, quotas and stop reason. A skipped target is unresolved for the visitor. Keep any separately authorized checks of missing addresses as dated evidence with their own settings. Do not promise a bulk URL import.

## Which direction did the crawl measure?

```sql
SELECT src.is_internal AS from_internal, dst.is_internal AS to_internal,
       COUNT(*) AS occurrences, COUNT(DISTINCT src.id) AS sources,
       COUNT(DISTINCT dst.id) AS targets
FROM links AS l
JOIN urls AS src ON src.id = l.source_url_id
JOIN urls AS dst ON dst.id = l.target_url_id
WHERE l.type = 'hyperlink'
GROUP BY src.is_internal, dst.is_internal
ORDER BY from_internal, to_internal
```

In this summary `1 → 0` means outgoing, `1 → 1` is internal. A missing `0 → 1` row cannot establish zero backlinks. Even when present, check scope, source identity and individual placements before counting publishers. A crawl of the receiving site alone cannot inventory referring pages. Request the smallest useful dated sample of source URL, original link, context and expected result.
