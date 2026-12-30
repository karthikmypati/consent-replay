"""Replay consent events ordered by sequence number and report which purposes are enabled per subject. A withdrawal switches off only its own purpose."""
import argparse
import json
import sys
from pathlib import Path



def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    choices = {}
    for _, user, purpose, enabled in sorted(data, key=lambda e: e[0]):
        current = choices.setdefault(user, set())
        if enabled:
            current.add(purpose)
        else:
            current.discard(purpose)
    return {user: sorted(selected) for user, selected in choices.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
