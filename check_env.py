#!/usr/bin/env python3
"""Check that .env contains every key defined in .env.example without printing secrets."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_env_keys(path: Path) -> dict[str, bool]:
    """Return mapping of KEY -> has_non_empty_value."""
    keys: dict[str, bool] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if key:
            keys[key] = bool(value.strip().strip("\"'"))
    return keys


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify .env keys match .env.example safely.")
    parser.add_argument("--example", default=".env.example")
    parser.add_argument("--env", dest="env_file", default=".env")
    args = parser.parse_args()

    example_path = Path(args.example)
    env_path = Path(args.env_file)

    if not example_path.exists():
        print(f"Missing template file: {example_path}")
        return 1
    if not env_path.exists():
        print(f"Missing env file: {env_path}")
        return 1

    expected = parse_env_keys(example_path)
    actual = parse_env_keys(env_path)

    missing = [k for k in expected if k not in actual]
    empty = [k for k in expected if k in actual and not actual[k]]
    extra = [k for k in actual if k not in expected]

    if missing:
        print("Missing keys:", ", ".join(missing))
    if empty:
        print("Empty keys:", ", ".join(empty))
    if extra:
        print("Extra keys (not in template):", ", ".join(extra))

    if not missing and not empty:
        print(f"OK: {len(expected)} required keys present in {env_path}.")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
