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

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Annotated as An

from rich.console import Console
from rich.table import Table
from typing_extensions import Doc

from insiders._internal.models import Account, Beneficiary, Sponsors

if TYPE_CHECKING:
    from insiders._internal.models import Sponsors


def _query_beneficiaries(
    sponsors: Sponsors,
    include_users: set[str],
    exclude_users: set[str],
) -> dict[str, Beneficiary]:
    """Add configured users without changing the sponsorship data."""
    beneficiaries = sponsors.beneficiaries.copy()
    known_names = {name.casefold() for name in beneficiaries}
    for name in sorted(include_users | exclude_users):
        if name.casefold() not in known_names:
            beneficiaries[name] = Beneficiary(user=Account(name=name, platform="github"), grant=False)
            known_names.add(name.casefold())
    return beneficiaries


def _has_insiders_access(
    beneficiary: Beneficiary,
    min_amount: int,
    include_users: set[str],
    exclude_users: set[str],
) -> bool:
    """Apply the same eligibility rules as GitHub team synchronization."""
    name = beneficiary.user.name.casefold()
    if name in exclude_users:
        return False
    return name in include_users or bool(beneficiary.grant and beneficiary.user.tier_sum >= min_amount)


def print_sponsors(
    sponsors: An[Sponsors, Doc("The sponsors to print.")],
    min_amount: An[int, Doc("The minimum total sponsorship amount for Insiders access.")],
    limit: An[int, Doc("The maximum number of users or sponsorships to print.")] = 0,
    *,
    sponsorships: An[bool, Doc("Whether to print sponsorships and all their beneficiaries.")] = False,
    insiders: An[bool, Doc("Only show users with Insiders access.")] = False,
    voters: An[bool, Doc("Only show users with positive voting power.")] = False,
    sponsor: An[str, Doc("Filter by sponsoring ACCOUNT@PLATFORM, defaulting to GitHub.")] = "",
    user: An[str, Doc("Filter by GitHub username.")] = "",
    include_users: An[set[str] | None, Doc("Users who always get Insiders access.")] = None,
    exclude_users: An[set[str] | None, Doc("Users who never get Insiders access.")] = None,
) -> None:
    """Print users' benefits or sponsorships and their beneficiaries.

    Filters are combined. Sponsorship filters select users without changing their
    total voting power or access from other sponsorships. In sponsorship view,
    show all beneficiaries of sponsorships linked to the selected users.
    """
    beneficiaries = _query_beneficiaries(sponsors, include_users or set(), exclude_users or set())
    included = {name.casefold() for name in include_users or ()}
    excluded = {name.casefold() for name in exclude_users or ()}
    access = {
        name: _has_insiders_access(beneficiary, min_amount, included, excluded)
        for name, beneficiary in beneficiaries.items()
    }

    selected_sponsorships = sponsors.sponsorships
    if sponsor:
        account_name, _, platform = sponsor.rpartition("@")
        if not account_name:
            account_name, platform = sponsor, "github"
        selected_sponsorships = [
            sp
            for sp in selected_sponsorships
            if sp.account.name.casefold() == account_name.casefold() and sp.account.platform == platform.casefold()
        ]
        affected_users = {name for sp in selected_sponsorships for name in sp.beneficiaries}
    else:
        affected_users = set(beneficiaries)

    selected_users = {
        name: beneficiary
        for name, beneficiary in beneficiaries.items()
        if name in affected_users
        and (not user or name.casefold() == user.casefold())
        and (not insiders or access[name])
        and (not voters or beneficiary.user.tier_sum > 0)
    }

    if sponsorships:
        if user or insiders or voters:
            selected_sponsorships = [
                sp for sp in selected_sponsorships if selected_users.keys() & sp.beneficiaries.keys()
            ]
        table = Table(title=f"Sponsorships ({f'showing {limit} of ' if limit else ''}{len(selected_sponsorships)})")
        table.add_column("Platform", no_wrap=True)
        table.add_column("Account", no_wrap=True)
        table.add_column("Created", no_wrap=True)
        table.add_column("Public", no_wrap=True)
        table.add_column("Amount", no_wrap=True)
        table.add_column("Beneficiaries", no_wrap=True)

        for index, sponsorship in enumerate(
            sorted(selected_sponsorships, key=lambda s: (s.account.platform, s.account.name.lower())),
            1,
        ):
            account = f"@{sponsorship.account.name}"
            url = f"[link={sponsorship.account.url}]{account}[/link]" if sponsorship.account.url else account
            users = [
                f"- {'🗝️' if access[benef.user.name] else ' '}  [link={benef.user.url}]{benef.user.name}[/link]"
                for benef in sorted(sponsorship.beneficiaries.values(), key=lambda b: b.user.name.lower())
            ]
            table.add_row(
                sponsorship.account.platform,
                url,
                sponsorship.created.strftime("%Y-%m-%d"),
                "" if sponsorship.private else "👁️",
                f"💲{sponsorship.amount}",
                "\n".join(users),
            )
            if index == limit:
                break

    else:
        table = Table(title=f"Sponsors ({f'showing {limit} of ' if limit else ''}{len(selected_users)} accounts)")
        table.add_column("User", no_wrap=True)
        table.add_column("Insider", no_wrap=True)
        table.add_column("Power", no_wrap=True)
        table.add_column("Sponsorships", no_wrap=True)

        for index, (name, beneficiary) in enumerate(
            sorted(selected_users.items(), key=lambda item: item[0].lower()), 1
        ):
            account = beneficiary.user
            url = f"[link={account.url}]{account.name}[/link]" if account.url else account.name
            linked_sponsorships = [
                f"- @{sp.account.name}@{sp.account.platform}: 💲{sp.amount}" for sp in account.sponsorships
            ]
            table.add_row(
                url,
                "🗝️" if access[name] else "",
                f"💪{account.tier_sum}",
                "\n".join(linked_sponsorships),
            )
            if index == limit:
                break

    console = Console()
    console.print(table)
