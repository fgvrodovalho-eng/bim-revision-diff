"""Compare two normalized coordination issue registers using persistent issue IDs."""
import argparse
import csv
import json
from pathlib import Path


def read_round(path):
    fields = ("issue_id", "location", "owner", "status")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        header = reader.fieldnames or []
        if not set(fields).issubset(header) or len(set(header)) != len(header):
            raise ValueError(f"{path}: expected unique columns including {', '.join(fields)}")
        issues = {}
        for row in reader:
            if None in row or any(row[k] is None for k in fields):
                raise ValueError(f"{path}:{reader.line_num}: malformed record")
            uid = row["issue_id"].strip()
            if not uid or uid in issues:
                raise ValueError(f"{path}:{reader.line_num}: missing or repeated issue ID {uid!r}")
            issues[uid] = {field: row[field].strip() for field in fields[1:]}
    return issues


def compare(previous, current):
    new = {uid: current[uid] for uid in sorted(current.keys() - previous.keys())}
    absent = {uid: previous[uid] for uid in sorted(previous.keys() - current.keys())}
    recurring = {}
    for uid in sorted(previous.keys() & current.keys()):
        changes = {k: {"from": old, "to": current[uid][k]}
                   for k, old in previous[uid].items() if old != current[uid][k]}
        recurring[uid] = {"current": current[uid], "changes": changes}
    return {"new": new, "recurring": recurring, "absent": absent}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=Path)
    parser.add_argument("current", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(read_round(args.previous), read_round(args.current)),
                         indent=2, ensure_ascii=False))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Cannot compare coordination rounds: {error}\n")
