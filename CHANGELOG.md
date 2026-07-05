# Changelog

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
