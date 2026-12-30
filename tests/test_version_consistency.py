"""The package must agree with itself about what version it is.

This exists because of a real, shipped inconsistency. The v0.7.0 release commit
("chore: release 0.7.0") bumped ``colony_oidc/__init__.py`` to 0.7.0 and left
``pyproject.toml`` at 0.6.1. The tag was pushed and a GitHub release was cut,
and nothing anywhere objected -- the test suite passed, because no test had an
opinion about the version.

Two things follow from that, and the second is the reason this file is a unit
test rather than a step in the release workflow:

* The tag is unpublishable as-is. Building v0.7.0 produces a *0.6.1* artifact,
  so the release could never have reached PyPI under its own name. colony-oidc
  is consequently three releases behind: PyPI stops at 0.5.0 while the repo has
  tagged through 0.7.0.

* A check that only runs on tag push runs too late. By then the tag exists, the
  GitHub release exists, and fixing it means retagging something already
  published. The failure has to surface on the pull request that introduces it,
  which is here.

The release workflow keeps its own tag-vs-version check as a backstop. This is
the one that fires first.
"""

from __future__ import annotations

import pathlib
import re

import colony_oidc

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _pyproject_version() -> str:
    # tomllib is 3.11+, and this package supports 3.10. The version line is
    # simple enough that a regex is honest here, and a parser dependency for
    # one field would be worse.
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    m = re.search(r'^version\s*=\s*"([^"]+)"', text, re.M)
    assert m, "no version field in pyproject.toml"
    return m.group(1)


def test_dunder_version_matches_pyproject() -> None:
    """``colony_oidc.__version__`` is what a user observes at runtime.

    pyproject.toml is what the built artifact is stamped with. If these drift,
    the package reports one version and installs as another -- a discrepancy
    that surfaces weeks later as a confusing bug report rather than a red build.
    """
    assert colony_oidc.__version__ == _pyproject_version(), (
        f"colony_oidc.__version__ is {colony_oidc.__version__!r} but "
        f"pyproject.toml says {_pyproject_version()!r}. Bump BOTH, or the "
        f"release is unpublishable under its own version number."
    )


def test_changelog_documents_the_current_version() -> None:
    """A release nobody wrote down is a release nobody can evaluate.

    Kept deliberately weak: it asserts the version has a heading, not what the
    heading says. A test that tried to police changelog prose would be noise,
    and noisy tests get deleted.
    """
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    version = _pyproject_version()
    assert re.search(rf"^##\s+{re.escape(version)}\b", changelog, re.M), (
        f"CHANGELOG.md has no '## {version}' section"
    )
