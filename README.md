# email-osint

A command-line OSINT (Open-Source Intelligence) tool that checks
whether an email address is registered on other online services —
Spotify, Twitter/X, GitHub, Amazon, Instagram, and 100+ more.

## What it does

Give it an email address, and it checks that email against ~122
different platforms to tell you where that email has an account.
It's useful for:

- **Checking your own digital footprint** — see every service tied
  to an old or current email of yours, so you know what to clean up
  or secure.
- **Security research / authorized pentesting** — mapping which
  services a target organization's email addresses are registered
  on, as part of a scoped, permitted engagement.

## How it works

Most signup and "forgot password" forms on websites quietly reveal
whether an email is already registered — for example, a signup form
might say *"this email is already in use"*, or a password-reset
form might behave differently for an email that has no account.

This tool sends a harmless request to each platform's public
signup/reset flow (no login, no password, no access to any account)
and reads that response to classify the email as:

| Result | Meaning |
|---|---|
| ✅ **Found** | The email has an account on that platform |
| ❌ **Not found** | Checked successfully, no account there |
| ❓ **Unknown / rate-limited** | The platform blocked/throttled the check — inconclusive |
| ⚠️ **Error** | The check itself failed (network issue, or the platform changed its signup page) |

All checks run **concurrently** (not one-by-one) so a full scan
across 122 services takes seconds, not minutes.

## Under the hood

- The core (`base.py`, `runner.py`, `cli.py`) is a small framework
  I built: it defines what a "module" is, runs all of them at once,
  and prints a clean summary.
- Most of the actual per-platform checks come from
  [`holehe`](https://github.com/megadose/holehe), an open-source
  library that maintains ~120 of these platform-specific checks.
  My `holehe_bridge.py` file plugs holehe's checks into this
  project's own format, so the CLI, tests, and structure are mine,
  while the constantly-changing per-platform logic stays maintained
  upstream.
- A couple of checks (like Gravatar) are built natively in this repo
  as an example of how to add a new platform yourself.

## ⚠️ Legal & ethical use

Only run this against emails you own or are explicitly authorized to
test. Checking someone else's email without consent may violate
platforms' Terms of Service and, depending on your location, privacy
or computer-misuse law. You're responsible for how you use it.
