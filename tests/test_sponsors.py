# SPDX-License-Identifier: ISC
#
# ISC License
#
# Copyright (c) 2023, Timothée Mazzucotelli and contributors
#
# Permission to use, copy, modify, and/or distribute this software for any
# purpose with or without fee is hereby granted, provided that the above
# copyright notice and this permission notice appear in all copies.
#
# THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
# WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
# MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
# ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
# WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
# ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
# OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

"""Tests for sponsor and beneficiary queries."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import TYPE_CHECKING

import httpx
import pytest

from insiders._internal import cli
from insiders._internal.clients.github import GitHub
from insiders._internal.clients.polar import Polar
from insiders._internal.config import Config
from insiders._internal.models import Account, Sponsors, Sponsorship, SponsorshipPlatform
from insiders._internal.ops.sponsors import print_sponsors

if TYPE_CHECKING:
    from pathlib import Path


@pytest.fixture(autouse=True)
def sponsor_data(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Use offline sponsorships with shared beneficiaries and access overrides."""
    config_path = tmp_path / "insiders.toml"
    config_path.write_text(
        """[sponsors]
minimum-amount = 10
include-users = ["maintainer"]
exclude-users = ["bob"]
[sponsors.github-beneficiaries]
alice = [{account = "diana", grant = true}]
[sponsors.polar-beneficiaries]
polarfan = [{account = "bob", grant = false}, {account = "carol", grant = true}]
""",
        encoding="utf8",
    )
    monkeypatch.setattr(cli.CommandMain, "_CONFIG", Config.from_file(config_path))
    monkeypatch.setenv("GITHUB_TOKEN", "github-test-token")
    monkeypatch.setenv("POLAR_TOKEN", "polar-test-token")
    monkeypatch.setenv("COLUMNS", "240")

    def sponsorship(
        name: str, amount: int, *, platform: SponsorshipPlatform = "github", is_org: bool = False, private: bool = False
    ) -> Sponsorship:
        return Sponsorship(
            account=Account(name=name, platform=platform, is_org=is_org),
            amount=amount,
            private=private,
            created=datetime(2026, 1, 1, tzinfo=UTC),
        )

    github_sponsors = Sponsors(
        sponsorships=[
            sponsorship("acme", 6, is_org=True),
            sponsorship("alice", 4),
            sponsorship("zero", 0),
            sponsorship("eve", 30, private=True),
        ]
    )
    polar_sponsors = Sponsors(sponsorships=[sponsorship("polarfan", 5, platform="polar")])

    def get_github_sponsors(_self: GitHub, *, exclude_private: bool = False) -> Sponsors:
        return Sponsors(
            sponsorships=[sp for sp in github_sponsors.sponsorships if not exclude_private or not sp.private]
        )

    def get_polar_sponsors(_self: Polar, *, exclude_private: bool = False) -> Sponsors:
        return Sponsors(
            sponsorships=[sp for sp in polar_sponsors.sponsorships if not exclude_private or not sp.private]
        )

    # Keep real consolidation so organization expansion and grant delegation are exercised.
    monkeypatch.setattr(GitHub, "get_sponsors", get_github_sponsors)
    monkeypatch.setattr(Polar, "get_sponsors", get_polar_sponsors)
    get_org_members = GitHub.get_org_members
    monkeypatch.setattr(
        GitHub, "get_org_members", lambda self, org: {"alice", "bob"} if org == "acme" else get_org_members(self, org)
    )


def test_list_insiders(capsys: pytest.CaptureFixture) -> None:
    """Access includes combined tiers and manual grants, with exclusions taking priority."""
    assert cli.main(["sponsors", "list", "--insiders"]) == 0

    output = capsys.readouterr().out
    assert "3 accounts" in output
    assert "alice" in output  # Her 6 + 4 total meets the threshold; neither tier does alone.
    assert "maintainer" in output
    assert "eve" in output
    assert "bob" not in output
    assert "carol" not in output
    assert "diana" not in output


def test_list_voters(capsys: pytest.CaptureFixture) -> None:
    """Access exclusions and grant delegation do not remove voting power."""
    assert cli.main(["sponsors", "list", "--voters"]) == 0

    output = capsys.readouterr().out
    assert "5 accounts" in output
    assert "alice" in output
    assert "bob" in output
    assert "carol" in output
    assert "diana" in output
    assert "eve" in output
    assert "maintainer" not in output
    assert "zero" not in output


@pytest.mark.parametrize(
    ("sponsor", "expected_users"), [("ACME", ("alice", "bob")), ("polarfan@polar", ("bob", "carol"))]
)
def test_list_sponsorship_beneficiaries(
    sponsor: str, expected_users: tuple[str, str], capsys: pytest.CaptureFixture
) -> None:
    """Select beneficiaries by account and platform, retaining their full voting power."""
    assert cli.main(["sponsors", "list", "--sponsor", sponsor]) == 0

    output = capsys.readouterr().out
    assert "2 accounts" in output
    for name in expected_users:
        assert name in output
    assert "💪11" in output  # Bob gets 6 from GitHub and 5 from Polar.
    assert "maintainer" not in output
    assert "eve" not in output


def test_combine_query_filters(capsys: pytest.CaptureFixture) -> None:
    """A sponsorship filter does not reduce the total amount used for access."""
    assert cli.main(["sponsors", "list", "--sponsor", "acme", "--insiders", "--voters"]) == 0

    output = capsys.readouterr().out
    assert "1 accounts" in output
    assert "alice" in output
    assert "💪10" in output
    assert "bob" not in output


def test_show_user(capsys: pytest.CaptureFixture) -> None:
    """Show a user's benefits, all linked sponsorships, and fellow beneficiaries."""
    assert cli.main(["sponsors", "show", "BoB"]) == 0

    output = capsys.readouterr().out
    assert "1 accounts" in output
    assert "Sponsorships (2)" in output
    assert "💪11" in output
    assert "@acme" in output
    assert "@polarfan" in output
    assert "alice" in output
    assert "carol" in output
    assert "eve" not in output
    assert "🗝" not in output.split("Sponsorships (2)")[0]  # Bob is excluded from access.


@pytest.mark.parametrize(("name", "has_access"), [("maintainer", True), ("carol", False), ("diana", False)])
def test_show_user_access(name: str, has_access: bool, capsys: pytest.CaptureFixture) -> None:
    """Show access for manually included users and beneficiaries below the threshold."""
    assert cli.main(["sponsors", "show", name]) == 0

    benefits = capsys.readouterr().out.split("Sponsorships (")[0]
    assert name in benefits
    assert ("🗝" in benefits) is has_access


def test_show_unknown_user(capsys: pytest.CaptureFixture) -> None:
    """Return a useful error when the user has no sponsorship or configured benefit."""
    assert cli.main(["sponsors", "show", "unknown"]) == 1

    assert "No sponsorships or configured benefits found" in capsys.readouterr().err


def test_show_requires_username(capsys: pytest.CaptureFixture) -> None:
    """A team configuration cannot replace the required username."""
    assert cli.main(["sponsors", "show"]) == 2

    assert "user" in capsys.readouterr().err.lower()


def test_public_sponsorships_only(capsys: pytest.CaptureFixture) -> None:
    """Private sponsorships contribute neither users nor power in public queries."""
    assert cli.main(["sponsors", "list", "--public", "--voters"]) == 0

    output = capsys.readouterr().out
    assert "4 accounts" in output
    assert "eve" not in output


def test_list_sponsorship_details(capsys: pytest.CaptureFixture) -> None:
    """A sponsorship query lists all users affected by that sponsorship."""
    assert cli.main(["sponsors", "list", "--sponsorships", "--sponsor", "polarfan@polar"]) == 0

    output = capsys.readouterr().out
    assert "Sponsorships (1)" in output
    assert "bob" in output
    assert "carol" in output
    assert "alice" not in output


def test_polar_only_beneficiaries(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture) -> None:
    """Polar beneficiaries are resolved even without a GitHub sponsorship token."""
    monkeypatch.delenv("GITHUB_TOKEN")

    assert cli.main(["sponsors", "show", "carol"]) == 0

    output = capsys.readouterr().out
    assert "💪5" in output
    assert "@polarfan" in output
    assert "bob" in output


def test_empty_queries(capsys: pytest.CaptureFixture) -> None:
    """An unmatched sponsorship produces empty tables without failing."""
    assert cli.main(["sponsors", "list", "--sponsor", "missing@polar"]) == 0

    assert "0 accounts" in capsys.readouterr().out


def test_print_sponsors_keeps_data_unchanged(capsys: pytest.CaptureFixture) -> None:
    """Displaying configured grants does not create or change sponsorships."""
    sponsors = Sponsors()

    print_sponsors(sponsors, min_amount=10, include_users={"maintainer"}, exclude_users={"maintainer"})

    output = capsys.readouterr().out
    assert "maintainer" in output
    assert "🗝" not in output  # An exclusion wins when a user occurs in both lists.
    assert not sponsors.sponsorships
    assert not sponsors.beneficiaries


def test_polar_organization_without_github_token(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    """A Polar sponsorship can benefit public GitHub organization members without a GitHub token."""
    monkeypatch.delenv("GITHUB_TOKEN")
    monkeypatch.setattr(cli.CommandMain._CONFIG, "sponsors_polar_beneficiaries", {"polarfan": ["&friends"]})

    def send(_self: httpx.Client, request: httpx.Request, **_kwargs: object) -> httpx.Response:
        # GitHub rejects an empty Bearer header; public lookups must omit authentication.
        assert request.url.path == "/orgs/friends/members"
        assert "Authorization" not in request.headers
        return httpx.Response(200, json=[{"login": "carol"}], request=request)

    monkeypatch.setattr(httpx.Client, "send", send)

    assert cli.main(["sponsors", "show", "carol"]) == 0

    output = capsys.readouterr().out
    assert "💪5" in output
    assert "@polarfan" in output
