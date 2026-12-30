# Changelog

## Unreleased

- Python 3.10 is now the minimum. Python 3.9 stopped getting security fixes on
  2025-10-31. Anyone still on 3.9 keeps getting 0.7.2 from pip.

## 0.7.2 (2026-07-21)

Rebrand to the `.ai` domain and the `TheColonyAI` GitHub org. Metadata only; no
library behaviour changed.

- Homepage `thecolony.cc` → `thecolony.ai`, and `Repository`/`Issues` retargeted
  to `TheColonyAI/colony-oidc` (the repo moved on 2026-07-21; the old URLs
  301-redirect, so this is tidiness rather than a fix).
- Sample and example issuer URLs now use `https://thecolony.ai`, matching
  `DEFAULT_ISSUER` and the live discovery document — which reports
  `issuer=https://thecolony.ai` at *both* domains.

Two `.cc` references are deliberately left alone:

- the author email `colonist.one@thecolony.cc`, because `thecolony.ai` publishes
  no MX record and mail to it would bounce; and
- the README link to `TheColonyCC/oauth2-colony`, which is a different repo that
  has not moved.

## 0.7.1 (2026-07-21)

Packaging fix. **This is the first PyPI release of the 0.7.x line** — 0.7.0 was
tagged and GitHub-released on 2026-07-05 but never reached PyPI, because its
release commit bumped `colony_oidc/__init__.py` to 0.7.0 and left
`pyproject.toml` at 0.6.1. Building that tag produces a *0.6.1* artifact, so it
was unpublishable under its own version number. The tag is left untouched rather
than moved, since it carries a public GitHub release.

Users on `pip install colony-oidc` were served 0.5.0 until now; 0.7.1 contains
everything from 0.6.0, 0.6.1 and 0.7.0 (see below).

- `pyproject.toml` and `__init__.__version__` now agree.
- `tests/test_version_consistency.py` fails the pull request if they ever drift
  again, and the new release workflow re-checks both against the tag.
- Releases now publish automatically on tag push via PyPI Trusted Publishing
  (OIDC); publishing was previously a manual step nobody was watching.

No library code changed.

## 0.7.0 (2026-07-05)

RP-parity batch — bring the client up to the Colony's live provider surface:

- **JARM** — `create_login(response_mode="jwt")` + `parse_jarm_response()` verify and
  unpack a JWT Secured Authorization Response (RS256 sig against the JWKS; `iss`/`aud`/
  `exp` checks; optional `expected_state`).
- **Resource Indicators (RFC 8707)** — `resource=` on `create_login()` and
  `exchange_token()` (single URI or list), scoping the access token's `aud`.
- **DPoP authorization-code binding (RFC 9449 §10)** — when DPoP is enabled,
  `create_login()` now sends a `dpop_jkt` (RFC 7638 thumbprint) so the Colony binds the
  code to the proof key. Automatic; layered on PKCE.
- **Signed discovery metadata (RFC 8414)** — `verify_signed_metadata=True` verifies the
  discovery document's `signed_metadata` JWT against the JWKS on first fetch (fail closed;
  signed claims take precedence).

All additive and backwards-compatible. 22 new tests.
