"""Summarize one JobDelta snapshot locally with Python 3.9 or newer.

    python3 departments.py snapshot.json > departments.csv

Export one complete Apify dataset as a JSON array with original field names.
Only snapshot rows (kind "open") with one shared UTC checkedAt are accepted.
Never combine runs. Two runs in the same second can be indistinguishable.
Identical board/jobId duplicates count once. Conflicting rows cause an error.
Empty datasets and monitor events cannot establish current department counts.

Check the run's SUMMARY for failures, skipped boards and total rows. Filters,
partial exports and zero-match boards cannot be inferred from these rows.
This counts listed posting IDs, not hires or headcount. Salary coverage means
nonblank extracted text. Company and department labels come from the dataset,
including slug fallbacks and blank departments. Import CSV columns as text in
spreadsheets. Formula-like labels get a protective apostrophe.
"""
import argparse
import csv
from datetime import datetime
import json
from pathlib import Path
import re
import sys
import unicodedata

HEADER = ("snapshot_utc", "company", "board", "department",
          "listed_postings", "postings_with_salary_text")
BOARD = re.compile(r"(?:greenhouse|ashby|lever|lever-eu):[a-zA-Z0-9][a-zA-Z0-9._-]{0,99}")


def safe_cell(label):
    probe = unicodedata.normalize("NFKC", label).lstrip(" \t\n\r\v\f\ufeff")
    if probe.startswith(("=", "+", "-", "@")) or label.startswith(("\t", "\r", "\n")):
        return "'" + label
    return label


def summarize(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty JSON array of raw snapshot rows.")
    seen, counts = {}, {}
    stamp = None
    for index, row in enumerate(rows, start=1):
        if not isinstance(row, dict) or row.get("kind") != "open":
            raise ValueError(f"Row {index} is not a snapshot posting.")
        for key in ("checkedAt", "company", "board", "department", "jobId", "salary"):
            value = row.get(key)
            if (not isinstance(value, str) or "\0" in value or
                    (key not in ("department", "salary") and not value.strip())):
                raise ValueError(f"Invalid or missing {key} in row {index}.")
        if not BOARD.fullmatch(row["board"]):
            raise ValueError(f"Invalid board in row {index}.")
        raw = row["checkedAt"]
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:Z|[+]00:00)", raw):
            raise ValueError(f"Invalid UTC checkedAt in row {index}.")
        when = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        if stamp is not None and stamp != when:
            raise ValueError("Mixed timestamps. Export a single snapshot.")
        stamp = when
        identity = row["board"], row["jobId"]
        if identity in seen:
            if seen[identity] != row:
                raise ValueError(f"Conflicting duplicate in row {index}.")
            continue
        seen[identity] = row
        group = row["company"], row["board"], row["department"]
        bucket = counts.setdefault(group, [0, 0])
        bucket[0] += 1
        bucket[1] += bool(row["salary"].strip())
    utc = stamp.isoformat().replace("+00:00", "Z")
    order = sorted(counts, key=lambda g: (g[0].casefold(), g[1], -counts[g][0], g[2]))
    return [(utc, safe_cell(c), b, safe_cell(d), *counts[c, b, d]) for c, b, d in order]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    try:
        output = summarize(json.loads(args.snapshot.read_text(encoding="utf-8-sig")))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    sys.stdout.reconfigure(encoding="utf-8", newline="")
    writer = csv.writer(sys.stdout)
    writer.writerow(HEADER)
    writer.writerows(output)


if __name__ == "__main__":
    main()
