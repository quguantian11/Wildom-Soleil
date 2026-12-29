"""Offline review intake for bibliographic metadata only. Never grants rights."""
import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from datetime import date
from pathlib import Path

LAYERS = ("canon", "treatise", "commentary", "research")
USES = ("internal", "quotation", "display", "search", "inference", "training",
        "redistribution", "commercial")
CHECKS = ("rights", "provenance", "fidelity", "interpretation",
          "editing", "suitability", "use")
FIELDS = {"id", "layer", "kind", "edition", "locator", "role", "request",
          "permitted", "checks", "review", "witness"}
REVIEW = {"reviewer", "date", "evidence_id", "approval_id"}
MAX_BYTES = 2_000_000


def present(s):
    return isinstance(s, str) and 0 < len(s) <= 256 and any(
        not ch.isspace() and not unicodedata.category(ch).startswith("C") for ch in s)


def token(s):
    return isinstance(s, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", s)


def review_complete(obj):
    if not isinstance(obj, dict) or set(obj) != REVIEW or not all(map(present, obj.values())):
        return False
    try:
        return date.fromisoformat(obj["date"]).isoformat() == obj["date"]
    except ValueError:
        return False


def issues(row, counts):
    if not isinstance(row, dict):
        return ["invalid_record"]
    errors = []
    uid = row.get("id")
    if not token(uid):
        errors.append("invalid_id")
    elif counts[uid] != 1:
        errors.append("duplicate_id")
    if set(row) - FIELDS:
        errors.append("unexpected_fields")
    if row.get("kind") != "source_metadata":
        errors.append("wrong_kind")
    if row.get("layer") not in LAYERS:
        errors.append("invalid_layer")
    for name in ("edition", "locator", "role", "witness"):
        if not present(row.get(name)):
            errors.append("missing_" + name)
    request, allowed = row.get("request"), row.get("permitted")
    if request not in USES:
        errors.append("invalid_request")
    if not isinstance(allowed, list) or not allowed or any(x not in USES for x in allowed):
        errors.append("invalid_permissions")
    elif request not in allowed:
        errors.append("outside_scope")
    checks = row.get("checks")
    if not isinstance(checks, dict) or set(checks) != set(CHECKS):
        errors.append("invalid_checks")
    elif not all(checks[k] is True for k in CHECKS):
        errors.append("pending_checks")
    if not review_complete(row.get("review")):
        errors.append("missing_review")
    return errors


def check(rows):
    if not isinstance(rows, list) or not 1 <= len(rows) <= 10000:
        raise ValueError("expected 1–10000 rows")
    counts = Counter(r["id"] for r in rows if isinstance(r, dict) and token(r.get("id")))
    results = []
    for index, row in enumerate(rows, 1):
        flags = issues(row, counts)
        # No user-supplied strings in output. Referring to the input row is enough.
        results.append({"row": index, "state": "hold" if flags else "human_review",
                        "reasons": flags, "released": False})
    return results


def unique_pairs(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate field")
        obj[key] = value
    return obj


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="local JSON array, metadata only")
    args = parser.parse_args(argv)
    try:
        with args.input.open("rb") as f:
            raw = f.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("too large")
        results = check(json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_pairs))
    except (OSError, ValueError, RecursionError):
        print("Cannot read input. Check file, encoding, size and schema.", file=sys.stderr)
        return 2
    print(json.dumps(results, indent=2))
    return int(any(r["state"] == "hold" for r in results))


if __name__ == "__main__":
    sys.exit(main())
