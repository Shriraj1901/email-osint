# email-osint

A small, modular OSINT tool that checks which online services an email
address is registered on — built as an extensible framework rather
than a single script, so new service checks can be added as
self-contained modules.

## ⚠️ Legal & ethical use

Only run this against email addresses you own or are explicitly
authorized to test (e.g. as part of a scoped penetration test or bug
bounty). Enumerating accounts tied to someone else's email without
consent may violate the target services' Terms of Service and, in
many jurisdictions, computer-misuse or privacy law. You are
responsible for how you use this tool.

## How it works

Each "module" implements a `check(email, client)` method that queries
one service's public-facing endpoint (e.g. a signup/availability
check) and classifies the response as `FOUND`, `NOT_FOUND`, `UNKNOWN`,
or `ERROR`. The runner fires all modules concurrently (capped at 20
in-flight requests) with `httpx` + `asyncio` and prints a summary,
sorted with `FOUND` results first.

### Service coverage

- **Native modules** (`email_osint/modules/*.py`) — built directly in
  this repo, e.g. `gravatar.py`.
- **holehe-backed modules** (`holehe_bridge.py`) — this project
  depends on [`holehe`](https://github.com/megadose/holehe) (MIT
  licensed) and dynamically wraps each of its ~120 service checkers
  (Instagram, Twitter/X, Spotify, GitHub, Amazon, Adobe, etc.) into
  this project's `Result`/`Status` format. This means you get broad,
  actively-maintained platform coverage without hand-copying and
  re-maintaining every platform's undocumented signup quirks inside
  this repo — `holehe_bridge.py` is the only file that needs to know
  how to translate holehe's output shape into ours.

```
email-osint/
├── email_osint/
│   ├── __init__.py
│   ├── base.py          # Result/Status types + BaseModule
│   ├── runner.py         # concurrent dispatch across modules
│   ├── cli.py             # command-line entry point
│   └── modules/
│       ├── __init__.py    # registry (ALL_MODULES)
│       ├── gravatar.py    # example: real, ToS-friendly module
│       └── _template.py   # copy this to add a new service
├── tests/
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Install

```bash
git clone https://github.com/Shriraj1901/email-osint.git
cd email-osint
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python -m email_osint.cli someone@example.com
```

Output:
```
Checking someone@example.com ...

[+] gravatar: found (avatar exists)

1/1 services returned FOUND
```

## Adding a new module

1. Copy `email_osint/modules/_template.py` → `email_osint/modules/yourservice.py`.
2. Implement `check()` against a **documented / public** endpoint where
   possible. Reverse-engineered internal endpoints are more fragile
   and carry more ToS risk — research each target's policy first.
3. Register your module in `email_osint/modules/__init__.py`.
4. Add a test in `tests/` (see `tests/test_gravatar.py` for the pattern).

## Testing

```bash
pip install -r requirements-dev.txt
pytest
```

## Roadmap

- [ ] Add rate-limit backoff per module
- [ ] JSON / CSV output mode
- [ ] Config file for API keys (e.g. HaveIBeenPwned)
- [ ] More modules (community contributions welcome via PR)

## License

MIT — see [LICENSE](LICENSE).
