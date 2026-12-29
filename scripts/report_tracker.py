"""Select tracker rows for a reply and remember their reported status."""
import argparse
import json
from pathlib import Path

STATUS = {
    "done": "Done",
    "open": "Open",
    "partial": "Open",
    "in progress": "Open",
    "blocked": "Blocked",
}


def read_rows(path):
    rows = []
    seen = set()
    for line in path.read_text().splitlines():
        parts = [part.strip() for part in line.split("|")]
        if len(parts) < 5 or not parts[1].isdigit():
            continue
        number, item, raw = parts[1:4]
        status = STATUS.get(raw.lower())
        if status is None or number in seen:
            raise ValueError(f"Invalid or duplicate tracker row {number}")
        seen.add(number)
        rows.append((number, item, status))
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tracker", type=Path, required=True)
    parser.add_argument("--state", type=Path)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args(argv)
    state_path = args.state or args.tracker.with_suffix(".reported.json")
    try:
        rows = read_rows(args.tracker)
        state = json.loads(state_path.read_text()) if state_path.exists() else {}
        if not isinstance(state, dict):
            raise ValueError("Reported state must be an object")
        shown = [
            row for row in rows
            if args.full or row[2] != "Done" or state.get(row[0]) != "Done"
        ]
        counts = {status: sum(row[2] == status for row in rows)
                  for status in ("Done", "Open", "Blocked")}
        print(f"Progress · {len(rows)} items · {counts['Done']} Done · "
              f"{counts['Open']} Open · {counts['Blocked']} Blocked")
        if shown:
            print("| ID | Task | Status |")
            print("|---|---|---|")
            for number, item, status in shown:
                print(f"| {number} | {item} | {status} |")
        if args.record:
            state.update({number: status for number, _, status in shown})
            state_path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")
        return 0
    except (OSError, ValueError) as exc:
        print(f"Tracker error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
