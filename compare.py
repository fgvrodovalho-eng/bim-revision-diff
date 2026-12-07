"""Compare like-for-like model schedule exports using a stable unique key."""
import argparse
import csv
import json
from pathlib import Path


def read_schedule(path, key):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        columns = reader.fieldnames or []
        if key not in columns or "" in columns or len(columns) != len(set(columns)):
            raise ValueError(f"{path}: expected named, unique columns including {key!r}")
        rows = {}
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path}:{reader.line_num}: wrong column count")
            uid = row[key].strip()
            if not uid or uid in rows:
                raise ValueError(f"{path}:{reader.line_num}: empty or repeated key {uid!r}")
            rows[uid] = {k: v.strip() for k, v in row.items() if k != key}
        return set(columns), rows


def compare(before, after):
    result = {"added": {}, "removed": {}, "modified": {}}
    for uid in sorted(before.keys() | after.keys()):
        if uid not in before:
            result["added"][uid] = after[uid]
        elif uid not in after:
            result["removed"][uid] = before[uid]
        else:
            fields = {k: {"before": v, "after": after[uid][k]}
                      for k, v in sorted(before[uid].items()) if v != after[uid][k]}
            if fields:
                result["modified"][uid] = fields
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--key", default="uid")
    args = parser.parse_args()
    try:
        columns, before = read_schedule(args.before, args.key)
        other_columns, after = read_schedule(args.after, args.key)
        if columns != other_columns:
            raise ValueError("Column sets differ; align both exports before comparing.")
        print(json.dumps(compare(before, after), indent=2, ensure_ascii=False))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Comparison failed: {error}\n")
