# Changelog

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
