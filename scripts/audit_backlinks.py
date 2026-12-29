"""Summarize one local CSV/TSV report and optional response evidence without making requests."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
import sys
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from http_routes import check as require, observations, request, trace


ALIASES = {"referring_page_url": "source_url", "referring_page_http_code": "source_http"}
FLAGS = ("is_spam", "nofollow", "sponsored", "ugc")
LOSS = ("lost_status", "drop_reason", "lost")


def hostname(url):
    return urlsplit(request(url)).hostname


def dates(row):
    try:
        parsed = {key: datetime.fromisoformat(row[key].replace("Z", "+00:00"))
                  for key in ("first_seen", "last_seen", "lost") if row.get(key)}
        if "first_seen" in parsed and "last_seen" in parsed:
            require(parsed["first_seen"] <= parsed["last_seen"], "reversed dates")
    except (ValueError, TypeError):
        raise ValueError("check ISO dates, time zones and first_seen <= last_seen") from None


def read_report(path):
    records = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        delimiter = "\t" if "\t" in stream.readline() else ","
        stream.seek(0)
        reader = csv.reader(stream, delimiter=delimiter, strict=True)
        keys = [field.strip().lower().replace(" ", "_") for field in next(reader, [])]
        fields = [ALIASES.get(key, key) for key in keys]
        require(fields and all(fields) and len(set(fields)) == len(fields), "empty or duplicate header")
        require({"source_url", "target_url"} <= set(fields), "expected source_url and target_url")
        for number, values in enumerate(reader, 1):
            try:
                require(len(fields) == len(values), "wrong column count")
                row = dict(zip(fields, values))
                host = hostname(row["source_url"])
                hostname(row["target_url"])
                dates(row)
                for key in LOSS:
                    require(not row.get(key) or row[key].strip(), f"whitespace-only {key}")
                for key in FLAGS:
                    if key in row:
                        row[key] = row[key].lower()
                        require(row[key] in ("", "true", "false"), f"check {key} boolean")
                size = row.get("links_in_group", "")
                require(not size or (size.isdecimal() and int(size) > 0), "invalid group size")
                status = row.get("source_http", "")
                require(status in ("", "0") or (len(status) == 3 and status.isascii()
                        and status.isdecimal() and 100 <= int(status) <= 599),
                        "invalid source_http")
                records.append(dict(row, host=host, number=number))
            except ValueError as exc:
                raise ValueError(f"record {number}: {exc}") from None
    require(records, "report has no records")
    return records, set(fields)


def routes(records, results, details):
    grouped = defaultdict(list)
    for row in records:
        grouped[row["target_url"].partition("#")[0]].append(row["number"])
    requests, totals, first = Counter(), Counter(), Counter()
    output = {"by_request": requests, "by_row": totals, "first_http_by_row": first}
    for url, numbers in grouped.items():
        codes, _, gap = trace(url, results, [])
        end = "missing_hop" if gap == "unresolved_redirect" else gap or str(codes[-1])
        requests[end] += 1
        totals[end] += len(numbers)
        first[str(codes[0]) if codes else end] += len(numbers)
        if details:
            output.setdefault("details", []).append(
                {"request": url, "records": numbers, "codes": codes, "end": end})
    return output


def anchors(records, details):
    counts, hosts, first = Counter(), defaultdict(set), {}
    for row in records:
        text = row["anchor"]
        counts[text] += 1
        hosts[text].add(row["host"])
        first.setdefault(text, row["number"])

    def top(metric):
        output = []
        for text in sorted(counts, key=metric, reverse=True)[:10]:
            item = {"first_record": first[text], "rows": counts[text], "hosts": len(hosts[text])}
            if details:
                item["text"] = text
            output.append(item)
        return output

    return {"distinct": len(counts), "host_text_pairs": sum(map(len, hosts.values())),
            "blank_rows": sum(n for text, n in counts.items() if not text.strip()),
            "by_rows": top(counts.get), "by_hosts": top(lambda text: len(hosts[text]))}


def summarize(rows, fields, responses, details):
    out = {"rows": len(rows), "source_urls": len({r["source_url"] for r in rows}),
           "hosts": len({r["host"] for r in rows}), "targets": len({r["target_url"] for r in rows}),
           "source_target_pairs": len({(r["source_url"], r["target_url"]) for r in rows}),
           "host_target_pairs": len({(r["host"], r["target_url"]) for r in rows})}
    if "links_in_group" in fields:
        sizes = [int(r["links_in_group"]) for r in rows if r["links_in_group"]]
        out["group_sizes"] = {"over_one": sum(n > 1 for n in sizes), "sum_reported": sum(sizes),
                              "missing": len(rows) - len(sizes)}
    if "source_http" in fields:
        out["source_http"] = Counter(r["source_http"] if r["source_http"] not in ("", "0") else "unknown"
                                     for r in rows)
    if "anchor" in fields:
        out["anchors"] = anchors(rows, details)
    for key in FLAGS:
        if key in fields:
            out.setdefault("flag_counts", {})[key] = Counter(r[key] or "unknown" for r in rows)
    if responses is not None:
        out["routes"] = routes(rows, responses, details)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("report", type=Path, help="UTF-8 CSV/TSV with source_url and target_url")
    parser.add_argument("--responses", nargs="+", action="extend", type=Path,
                        help="disjoint files from one phase, JSON lists or complete OpenLinx SQL results")
    parser.add_argument("--details", action="store_true", help="include private request URLs and top texts")
    args = parser.parse_args()
    try:
        rows, fields = read_report(args.report)
        responses = observations(args.responses) if args.responses else None
        output = {"unit": "report records, no placement or ranking inference",
                  "all": summarize(rows, fields, responses, args.details),
                  "loss_fields": {key: sum(bool(r[key]) for r in rows) for key in LOSS if key in fields}}
        if set(LOSS) <= fields:
            subset = [r for r in rows if not any(r[k] for k in LOSS)]
            output["no_loss_fields"] = summarize(subset, fields, responses, args.details)
    except (OSError, UnicodeError, csv.Error):
        parser.error("cannot read the local UTF-8 report or response evidence")
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
