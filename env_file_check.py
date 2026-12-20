#!/usr/bin/env python3
"""Check a .env file against its .env.example template.

Reports keys that are missing, present but empty, or extra (not in the
template) — without ever printing a single value, so the output is safe
to paste into an issue or CI log. Exit code 1 when something is wrong,
0 when the file matches the template. Standard library only.
"""
import argparse, re, sys

KEY_RE = re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=(.*)$")

def parse_env(text):
    """Return {key: value} plus a list of duplicate keys."""
    values, duplicates = {}, []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        m = KEY_RE.match(line)
        if not m:
            continue
        key, raw = m.group(1), m.group(2).strip()
        if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\"'":
            raw = raw[1:-1]
        elif " #" in raw:
            raw = raw.split(" #", 1)[0].strip()
        if key in values:
            duplicates.append(key)
        values[key] = raw
    return values, duplicates

def check(example_text, env_text):
    example, _ = parse_env(example_text)
    env, duplicates = parse_env(env_text)
    return {
        "missing": sorted(k for k in example if k not in env),
        "empty": sorted(k for k in example if k in env and env[k] == ""),
        "extra": sorted(k for k in env if k not in example),
        "duplicates": sorted(set(duplicates)),
    }

def main(argv=None):
    p = argparse.ArgumentParser(description="Check .env against .env.example (values never printed).")
    p.add_argument("--example", default=".env.example", help="template file")
    p.add_argument("--env", default=".env", help="actual env file")
    p.add_argument("--allow-extra", action="store_true", help="do not fail on extra keys")
    a = p.parse_args(argv)
    try:
        example_text = open(a.example, encoding="utf-8").read()
        env_text = open(a.env, encoding="utf-8").read()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    result = check(example_text, env_text)
    labels = {"missing": "MISSING (in example, not in env)",
              "empty": "EMPTY (present but no value)",
              "extra": "EXTRA (in env, not in example)",
              "duplicates": "DUPLICATE keys in env"}
    problems = 0
    for kind in ("missing", "empty", "extra", "duplicates"):
        keys = result[kind]
        if keys:
            print(f"{labels[kind]}: {', '.join(keys)}")
            if not (kind == "extra" and a.allow_extra):
                problems += len(keys)
    if problems:
        print(f"\n{problems} problem(s) found. Values were not printed.")
        return 1
    print("OK: env matches the example template. Values were not printed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
