# env-file-check

Check your `.env` against `.env.example`: which keys are **missing**, which
are **empty**, which are **extra** — without ever printing a value, so the
output is safe for CI logs and bug reports. Zero dependencies.

The classic failure: a teammate adds `STRIPE_WEBHOOK_SECRET` to the example,
your local `.env` does not have it, and the app crashes an hour later with a
cryptic error. Run this first.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/env-file-check
cd env-file-check
python3 env_file_check.py --example examples/.env.example --env .env
```

Example output (exit code 1):

```text
MISSING (in example, not in env): API_KEY
EMPTY (present but no value): DEBUG
EXTRA (in env, not in example): OLD_TOKEN

3 problem(s) found. Values were not printed.
```

## Options

- `--example PATH` / `--env PATH` — defaults `.env.example` and `.env`
- `--allow-extra` — extra keys are reported but do not fail the check

Exit codes: `0` match, `1` problems found, `2` file unreadable.
Handles `export KEY=...`, quoted values, inline comments, duplicate keys.

## Tests

```bash
python3 -m unittest -v
```

## License

MIT
