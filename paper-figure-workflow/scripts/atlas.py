#!/usr/bin/env python3
"""Find paper figure precedents in a local Fig1 Atlas index."""

import argparse
import json
import re
from pathlib import Path


SAMPLE = Path(__file__).resolve().parents[1] / "references" / "atlas-sample.jsonl"
UPSTREAM_RECORDS = "https://github.com/pengzhangzhi/Fig1-Atlas/blob/main/data/papers"
ROLES = (
    "analysis-finding", "before-after", "concept", "overview-framework",
    "pipeline", "prior-vs-ours", "problem-setup", "teaser-result",
)


def load_index(path):
    raw = path.read_text(encoding="utf-8-sig").strip()
    if raw.startswith("["):
        records = json.loads(raw)
    else:
        records = []
        for number, line in enumerate(raw.splitlines(), start=1):
            if line.strip():
                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError as error:
                    raise ValueError(f"line {number}: {error.msg}") from error

    for number, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"record {number}: expected a JSON object")
        for field in ("id", "title", "venue", "role"):
            if not isinstance(record.get(field), str) or not record[field].strip():
                raise ValueError(f"record {number}: expected a nonempty {field!r} field")
        tags = record.get("tags", [])
        if not isinstance(tags, list) or not all(isinstance(tag, str) for tag in tags):
            raise ValueError(f"record {number}: expected 'tags' to be a list of strings")
    return records


def csv_terms(value):
    return {part.strip().casefold() for part in value.split(",") if part.strip()}


def tokens(value):
    return set(re.findall(r"[^\W_]+", value.casefold()))


def rank_matches(records, roles, tags, query, venue):
    matches = []
    for record in records:
        if venue and venue not in record["venue"].casefold():
            continue
        role_score = 2 if record["role"] in roles else int(record.get("role2") in roles)
        if roles and role_score == 0:
            continue

        record_tags = [tag.casefold() for tag in record.get("tags", [])]
        tag_hits = sum(any(tag in entry for entry in record_tags) for tag in tags)
        searchable = " ".join(
            [record["title"], str(record.get("claim") or ""),
             str(record.get("layout") or ""), *record_tags]
        )
        word_hits = len(query & tokens(searchable)) if query else 0
        if (tags or query) and not (tag_hits or word_hits):
            continue
        matches.append((role_score, 2 * tag_hits + word_hits, record))

    matches.sort(key=lambda hit: (-hit[0], -hit[1], hit[2]["id"]))
    return [record for _, _, record in matches]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", default="", help="comma-separated roles: " + ", ".join(ROLES))
    parser.add_argument("--tags", default="", help="comma-separated Atlas tag fragments")
    parser.add_argument("--query", default="", help="words to match in title, claim, layout, or tags")
    parser.add_argument("--venue", default="", help="case-insensitive substring, e.g. ICLR")
    parser.add_argument("--index", type=Path, default=SAMPLE, help="local JSON Lines or JSON array")
    parser.add_argument("--limit", type=int, default=5, help="maximum number of results")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")

    roles = csv_terms(args.role)
    unknown_roles = roles.difference(ROLES)
    if unknown_roles:
        parser.error("unknown role(s): " + ", ".join(sorted(unknown_roles)))
    try:
        records = load_index(args.index)
    except (OSError, ValueError) as error:
        parser.error(f"cannot read {args.index}: {error}")

    matches = rank_matches(
        records, roles, csv_terms(args.tags), tokens(args.query), args.venue.strip().casefold()
    )
    if not matches:
        print("No matches. Try the role alone or broaden the query.")
        return

    for record in matches[:args.limit]:
        paper_id = record["id"]
        source = record.get("url") or f"{UPSTREAM_RECORDS}/{paper_id}/meta.json"
        print(f'{record["id"]} | {record["venue"]} | {record["role"]} | {record["title"]}')
        print(f'  Atlas claim: {record.get("claim") or "unavailable"}')
        print(f'  Layout: {record.get("layout") or "unavailable"}')
        print(f'  Tags: {", ".join(record.get("tags", [])) or "unavailable"}')
        print(f"  Source: {source}")


if __name__ == "__main__":
    main()
