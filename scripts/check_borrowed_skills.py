"""Compare reviewed upstream skill digests with their current source files."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = ROOT / "library" / "borrowed-skills.json"


def fetch_digest(url):
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.hostname != "raw.githubusercontent.com":
        raise ValueError("Expected a raw GitHub file URL")
    with urlopen(url, timeout=20) as response:
        return hashlib.sha256(response.read()).hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY)
    parser.add_argument("--record", action="store_true", help="Record digests after review")
    args = parser.parse_args(argv)
    try:
        rows = json.loads(args.registry.read_text())
        if not isinstance(rows, list):
            raise ValueError("Registry must be a list")
        for row in rows:
            if not isinstance(row, dict) or not row.get("local") or not row.get("url"):
                raise ValueError("Each row needs local and url")
    except (OSError, ValueError) as exc:
        print(f"Registry error: {exc}")
        return 2

    results = []
    failed = False
    changed = False
    for row in rows:
        try:
            digest = fetch_digest(row["url"])
        except (OSError, ValueError) as exc:
            print(f"{row['local']}: unavailable ({exc})")
            failed = True
            continue
        old = row.get("sha256")
        status = "UNRECORDED" if not old else "same" if old == digest else "CHANGED"
        print(f"{row['local']}: {status}")
        changed |= status != "same"
        results.append((row, digest))

    if not rows:
        print("No borrowed sources configured")
    if failed:
        return 2
    if args.record:
        for row, digest in results:
            row["sha256"] = digest
        args.registry.write_text(json.dumps(rows, indent=2) + "\n")
        print("Recorded reviewed digests")
        return 0
    return 1 if changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
